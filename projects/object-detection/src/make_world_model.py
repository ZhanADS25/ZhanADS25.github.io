"""
Создаёт модель YOLO-World со своими классами из classes.txt (тетрадь, ручка ...).
YOLO-World понимает названия объектов текстом, обучение не нужно.

Запуск:  python src/make_world_model.py
Результат: models/world_custom.pt  (дальше работает без интернета)
"""
from pathlib import Path

from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent.parent


def main():
    classes_file = ROOT / "classes.txt"
    classes = [c.strip() for c in classes_file.read_text(encoding="utf-8").splitlines()
               if c.strip() and not c.startswith("#")]
    print("Классы:", classes)

    (ROOT / "models").mkdir(exist_ok=True)
    model = YOLO("yolov8s-worldv2.pt")       # скачается автоматически (~25 МБ)
    model.set_classes(classes)               # при первом запуске скачает CLIP (~340 МБ)
    out = ROOT / "models" / "world_custom.pt"
    model.save(str(out))
    print("Сохранено:", out)


if __name__ == "__main__":
    main()
