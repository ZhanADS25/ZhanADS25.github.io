"""
Object detection с камеры ноутбука (YOLOv8 / YOLO-World + OpenCV) + распознавание лиц.

Запуск:
    python src/detect_webcam.py                                  # готовая модель (80 классов COCO)
    python src/detect_webcam.py --model models/world_custom.pt   # свои классы: notebook, pen ...
    python src/detect_webcam.py --faces                          # подписывать людей по именам
    python src/detect_webcam.py --thermal                        # «тепловизорный» стиль

Клавиши в окне:  q — выход,  s — сохранить скриншот в outputs/
"""
import argparse
import time
from pathlib import Path

import cv2
from ultralytics import YOLO

from camera import open_camera

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = ROOT / "outputs"

WHITE, GREEN, RED, BLACK = (255, 255, 255), (0, 200, 0), (0, 0, 255), (0, 0, 0)


def parse_args():
    p = argparse.ArgumentParser(description="YOLOv8 webcam object detection")
    p.add_argument("--model", default="yolov8n.pt",
                   help="yolov8n.pt / models/world_custom.pt / runs/.../best.pt")
    p.add_argument("--camera", type=int, default=0, help="номер камеры (0 = встроенная)")
    p.add_argument("--conf", type=float, default=0.5, help="порог уверенности 0..1")
    p.add_argument("--thermal", action="store_true", help="тепловизорный стиль")
    p.add_argument("--faces", action="store_true", help="распознавать людей по лицам")
    return p.parse_args()


def put_label(frame, text, x, y, bg):
    (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
    y = max(y, th + 8)
    cv2.rectangle(frame, (x, y - th - 8), (x + tw + 4, y), bg, -1)
    cv2.putText(frame, text, (x + 2, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                BLACK if bg == WHITE else WHITE, 2)


def main():
    args = parse_args()
    OUTPUTS.mkdir(exist_ok=True)

    print(f"Загружаю модель {args.model} ...")
    model = YOLO(args.model)
    names = model.names

    fid = None
    if args.faces:
        from faces import FaceID
        fid = FaceID()
        people = sorted(set(fid.names))
        print("Люди в базе:", ", ".join(people) if people else "(пусто — запусти enroll_face.bat)")

    cap = open_camera(args.camera)
    if cap is None:
        raise SystemExit("Камера не открылась. Проверь клавишу камеры (F10), "
                         "Параметры -> Конфиденциальность -> Камера, закрой Zoom/Teams.")

    title = "Thermal-style Object Detection" if args.thermal else "Object Detection"
    print(f"{title} started. Press q to stop.")
    prev = time.time()

    while True:
        ok, frame = cap.read()
        if not ok:
            print("Не удалось прочитать кадр.")
            break
        frame = cv2.flip(frame, 1)
        result = model(frame, conf=args.conf, verbose=False)[0]

        # --- лица: кто это ---
        identified = []  # (x, y, w, h, name, sim)
        if fid is not None:
            for face in fid.detect(frame):
                emb, _ = fid.embed(frame, face)
                name, sim = fid.identify(emb)
                x, y, w, h = map(int, face[:4])
                identified.append((x, y, w, h, name, sim))

        view = frame
        if args.thermal:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            view = cv2.applyColorMap(gray, cv2.COLORMAP_PLASMA)

        # --- объекты ---
        count = 0
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_name = names[int(box.cls[0])]
            conf = float(box.conf[0])
            label = f"{cls_name} {conf:.2f}"
            if cls_name == "person":
                # если внутри рамки человека есть узнанное лицо — пишем имя
                for fx, fy, fw, fh, pname, sim in identified:
                    cx, cy = fx + fw // 2, fy + fh // 2
                    if x1 <= cx <= x2 and y1 <= cy <= y2 and pname != "Unknown":
                        label = f"{pname} (person {conf:.2f})"
                        break
            cv2.rectangle(view, (x1, y1), (x2, y2), WHITE, 2)
            put_label(view, label, x1, y1, WHITE)
            count += 1

        for fx, fy, fw, fh, pname, sim in identified:
            color = GREEN if pname != "Unknown" else RED
            cv2.rectangle(view, (fx, fy), (fx + fw, fy + fh), color, 2)
            put_label(view, f"{pname} {sim:.2f}", fx, fy + fh + 22, color)

        now = time.time()
        fps = 1 / max(now - prev, 1e-6)
        prev = now
        cv2.putText(view, f"FPS: {fps:.1f}  Objects: {count}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow(title, view)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("s"):
            path = OUTPUTS / f"webcam_{int(now)}.jpg"
            cv2.imwrite(str(path), view)
            print(f"Сохранено: {path}")

    cap.release()
    cv2.destroyAllWindows()
    print("Stopped.")


if __name__ == "__main__":
    main()
