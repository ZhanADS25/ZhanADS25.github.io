"""
Обучение своей модели на датасете из Roboflow (классы: glasses, person, book, bottle ...).

1) В Roboflow: Export Dataset -> формат "YOLOv8" -> Download zip.
2) Распакуй в папку dataset/ рядом с src/  (внутри должен быть data.yaml).
3) python src/train.py --epochs 50
4) Готовая модель: runs/detect/train/weights/best.pt
   Запуск с камерой: python src/detect_webcam.py --model runs/detect/train/weights/best.pt
"""
import argparse
from pathlib import Path

from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", default=str(ROOT / "dataset" / "data.yaml"))
    p.add_argument("--epochs", type=int, default=50)
    p.add_argument("--imgsz", type=int, default=640)
    p.add_argument("--batch", type=int, default=8, help="уменьши до 4, если не хватает памяти")
    p.add_argument("--device", default=None, help="0 = видеокарта NVIDIA, cpu = процессор")
    args = p.parse_args()

    if not Path(args.data).exists():
        raise SystemExit(f"Не найден {args.data}. Скачай датасет из Roboflow в формате YOLOv8.")

    model = YOLO("yolov8n.pt")        # дообучаем готовую модель (transfer learning)
    model.train(data=args.data, epochs=args.epochs, imgsz=args.imgsz,
                batch=args.batch, device=args.device, project=str(ROOT / "runs" / "detect"))
    metrics = model.val()
    print(f"mAP50: {metrics.box.map50:.3f}   mAP50-95: {metrics.box.map:.3f}")


if __name__ == "__main__":
    main()
