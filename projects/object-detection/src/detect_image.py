"""
Детекция объектов на фотографиях из папки images/ -> результат в outputs/.

Запуск:
    python src/detect_image.py                       # все фото из images/
    python src/detect_image.py --source images/cat.jpg
    python src/detect_image.py --model best.pt       # своя модель
"""
import argparse
from pathlib import Path

import cv2
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent.parent
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="yolov8n.pt")
    p.add_argument("--source", default=str(ROOT / "images"))
    p.add_argument("--conf", type=float, default=0.4)
    args = p.parse_args()

    src = Path(args.source)
    files = [src] if src.is_file() else sorted(f for f in src.iterdir() if f.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"Нет картинок в {src}. Положи .jpg/.png/.webp в папку images/")

    out_dir = ROOT / "outputs"
    out_dir.mkdir(exist_ok=True)
    model = YOLO(args.model)

    for f in files:
        img = cv2.imread(str(f))
        if img is None:
            print(f"Пропуск (не читается): {f.name}")
            continue
        result = model(img, conf=args.conf, verbose=False)[0]
        annotated = result.plot()                          # рамки + подписи
        out = out_dir / f"detected_{f.stem}.jpg"
        cv2.imwrite(str(out), annotated)

        found = [f"{model.names[int(c)]} {float(s):.2f}"
                 for c, s in zip(result.boxes.cls, result.boxes.conf)]
        print(f"{f.name}: {', '.join(found) or 'ничего не найдено'}  ->  {out.name}")


if __name__ == "__main__":
    main()
