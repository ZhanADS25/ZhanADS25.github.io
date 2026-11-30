"""Открытие камеры ноутбука: перебирает драйверы Windows и номера камер."""
import cv2


def open_camera(preferred_index=0):
    backends = [("DirectShow", cv2.CAP_DSHOW), ("MediaFoundation", cv2.CAP_MSMF), ("Auto", cv2.CAP_ANY)]
    indices = [preferred_index] + [i for i in range(3) if i != preferred_index]
    for idx in indices:
        for name, api in backends:
            cap = cv2.VideoCapture(idx, api)
            if cap.isOpened():
                ok, _ = cap.read()
                if ok:
                    print(f"Камера открыта: index={idx}, backend={name}")
                    return cap
            cap.release()
    return None
