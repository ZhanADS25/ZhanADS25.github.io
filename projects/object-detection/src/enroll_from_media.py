"""
Запись лиц из фото/видео (без камеры).

Структура:  faces_input/<Имя>/  — фото (.jpg .png .webp) и/или видео (.mp4 .mov .avi)
Запуск:     python src/enroll_from_media.py            # все папки в faces_input
            python src/enroll_from_media.py --name Aibek
На каждом фото/кадре берётся самое крупное лицо. Старые записи этого имени заменяются.
"""
import argparse
from pathlib import Path

import cv2
import numpy as np

from faces import FACES_DIR, ROOT, FaceID, load_db, save_db

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
VID_EXT = {".mp4", ".mov", ".avi", ".mkv", ".m4v", ".3gp"}
INPUT = ROOT / "faces_input"


def shrink(img, max_side=1280):
    h, w = img.shape[:2]
    s = max_side / max(h, w)
    return cv2.resize(img, (int(w * s), int(h * s))) if s < 1 else img


def frames_from_video(path, max_frames=30):
    cap = cv2.VideoCapture(str(path))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 300
    step = max(1, total // max_frames)
    i = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if i % step == 0:
            yield frame
        i += 1
    cap.release()


def enroll(fid, name, folder):
    files = sorted(f for f in folder.iterdir() if f.suffix.lower() in IMG_EXT | VID_EXT)
    out_dir = FACES_DIR / name
    out_dir.mkdir(parents=True, exist_ok=True)
    embs = []
    for f in files:
        frames = frames_from_video(f) if f.suffix.lower() in VID_EXT else [cv2.imread(str(f))]
        used = 0
        for frame in frames:
            if frame is None:
                continue
            frame = shrink(frame)
            faces = fid.detect(frame)
            if len(faces) == 0:
                continue
            face = max(faces, key=lambda r: r[2] * r[3])      # самое крупное лицо
            emb, crop = fid.embed(frame, face)
            embs.append(emb)
            cv2.imwrite(str(out_dir / f"{name}_{f.stem}_{used:03d}.jpg"), crop)
            used += 1
        print(f"  {f.name}: лиц взято {used}")
    return embs


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", help="только эта папка из faces_input")
    args = p.parse_args()

    if not INPUT.exists():
        raise SystemExit(f"Нет папки {INPUT}")
    folders = [INPUT / args.name] if args.name else [d for d in INPUT.iterdir() if d.is_dir()]

    fid = FaceID()
    names, db = load_db()
    for folder in folders:
        name = folder.name
        print(f"== {name} ==")
        embs = enroll(fid, name, folder)
        if not embs:
            print(f"  ВНИМАНИЕ: у {name} не найдено ни одного лица.")
            continue
        keep = [i for i, n in enumerate(names) if n != name]
        names = [names[i] for i in keep] + [name] * len(embs)
        db = np.vstack([db[keep], np.array(embs, dtype=np.float32)])
        print(f"  записано {len(embs)} снимков лица")

    save_db(names, db)
    counts = {n: names.count(n) for n in sorted(set(names))}
    print("В базе:", ", ".join(f"{n} ({c})" for n, c in counts.items()))


if __name__ == "__main__":
    main()
