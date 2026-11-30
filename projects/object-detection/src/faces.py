"""
Распознавание лиц (кто именно в кадре): YuNet находит лицо, SFace превращает его
в вектор из 128 чисел (embedding). Сравниваем с сохранёнными векторами людей
из faces/db.npz по косинусному сходству.
"""
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
FACES_DIR = ROOT / "faces"
DB_PATH = FACES_DIR / "db.npz"
YUNET = MODELS / "face_detection_yunet_2023mar.onnx"
SFACE = MODELS / "face_recognition_sface_2021dec.onnx"

# Порог сходства для SFace (рекомендация OpenCV: 0.363). Выше -> строже.
COSINE_THRESHOLD = 0.40


def load_db():
    if DB_PATH.exists():
        data = np.load(DB_PATH, allow_pickle=False)
        return list(data["names"]), data["embs"].astype(np.float32)
    return [], np.zeros((0, 128), dtype=np.float32)


def save_db(names, embs):
    FACES_DIR.mkdir(exist_ok=True)
    np.savez(DB_PATH, names=np.array(names), embs=np.asarray(embs, dtype=np.float32))


class FaceID:
    def __init__(self):
        for p in (YUNET, SFACE):
            if not p.exists():
                raise SystemExit(f"Нет файла модели {p}. Запусти setup_custom.bat")
        self.detector = cv2.FaceDetectorYN.create(str(YUNET), "", (320, 320), 0.8, 0.3, 5000)
        self.recognizer = cv2.FaceRecognizerSF.create(str(SFACE), "")
        self.names, self.embs = load_db()

    def detect(self, frame):
        """Возвращает массив лиц: [x, y, w, h, 5 точек..., score]."""
        h, w = frame.shape[:2]
        self.detector.setInputSize((w, h))
        _, faces = self.detector.detect(frame)
        return [] if faces is None else faces

    def embed(self, frame, face):
        aligned = self.recognizer.alignCrop(frame, face)
        feat = self.recognizer.feature(aligned).astype(np.float32).ravel()
        return feat / (np.linalg.norm(feat) + 1e-9), aligned

    def identify(self, emb):
        """-> (имя, сходство). 'Unknown', если никто не похож."""
        if len(self.embs) == 0:
            return "Unknown", 0.0
        sims = self.embs @ emb
        i = int(np.argmax(sims))
        best = float(sims[i])
        return (self.names[i], best) if best >= COSINE_THRESHOLD else ("Unknown", best)
