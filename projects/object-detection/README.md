# Object Detection с камерой ноутбука (YOLOv8 + OpenCV)

## Структура
```
object-detection/
├── src/
│   ├── detect_webcam.py   # камера ноутбука в реальном времени (+ --thermal)
│   ├── detect_image.py    # фото из images/ -> outputs/
│   └── train.py           # обучение своей модели (Roboflow)
├── images/                # сюда кидаешь фотки для теста
├── outputs/               # сюда сохраняются результаты
└── requirements.txt
```

## 1. Установка (Windows, VS Code)
1. Python 3.10–3.12 с python.org (галочка **Add Python to PATH**).
2. VS Code -> File -> Open Folder -> папка `object-detection`.
3. Терминал (Ctrl+`):
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Если PowerShell ругается на activate:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, потом снова activate.

## 2. Запуск с камерой (готовая модель, без обучения)
```
python src/detect_webcam.py
python src/detect_webcam.py --thermal
```
`q` — выход, `s` — скриншот в outputs/.
Готовая модель знает 80 классов COCO: person, bottle, book, cell phone, cup, laptop, chair, keyboard, mouse и др.
**glasses (очков) в ней нет** — для этого нужна своя модель (шаг 4).

## 3. Детекция на фото
Положи фото в `images/`, затем:
```
python src/detect_image.py
```

## 4. Своя модель через Roboflow
1. roboflow.com -> Create Project -> **Object Detection**.
2. Загрузи 100–300 фото (разный свет, фон, ракурсы).
3. **Annotate**: обводишь каждый объект прямоугольником и ставишь класс
   (glasses, person, book, bottle).
4. Generate -> Train/Valid/Test split 70/20/10 -> Augmentation (Flip, Brightness).
5. Export Dataset -> формат **YOLOv8** -> Download zip -> распакуй в `dataset/`.
6. Обучение:
```
python src/train.py --epochs 50
```
7. Запуск своей модели:
```
python src/detect_webcam.py --model runs/detect/train/weights/best.pt
```
Без видеокарты NVIDIA обучение идёт медленно — можно обучить в Google Colab
и скачать только `best.pt`.

## Частые ошибки
- Камера не открывается -> закрой Zoom/Teams/Camera, попробуй `--camera 1`.
- Тормозит -> используй `yolov8n.pt`, она самая быстрая.
- `No module named ultralytics` -> не активирован `.venv`.
