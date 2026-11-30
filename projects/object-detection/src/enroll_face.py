"""
Запись лица человека в базу (faces/db.npz).

Запуск:  python src/enroll_face.py --name Zhan
Сядь перед камерой, медленно поворачивай голову влево-вправо, вверх-вниз.
Программа сама сделает --count снимков лица. q — выход досрочно.
--reset удаляет старые записи этого имени перед новой записью.
"""
import argparse
import time

import cv2
import numpy as np

from camera import open_camera
from faces import FACES_DIR, FaceID, load_db, save_db


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True, help="Имя латиницей, например Zhan")
    p.add_argument("--count", type=int, default=20)
    p.add_argument("--camera", type=int, default=0)
    p.add_argument("--reset", action="store_true")
    args = p.parse_args()
    name = args.name.strip()

    fid = FaceID()
    names, embs = load_db()
    if args.reset and name in names:
        keep = [i for i, n in enumerate(names) if n != name]
        names, embs = [names[i] for i in keep], embs[keep]
        print(f"Старые записи '{name}' удалены.")

    person_dir = FACES_DIR / name
    person_dir.mkdir(parents=True, exist_ok=True)

    cap = open_camera(args.camera)
    if cap is None:
        raise SystemExit("Камера не открылась.")

    new_embs, last = [], 0.0
    print(f"Запись лица '{name}'. Смотри в камеру и медленно поворачивай голову.")
    while len(new_embs) < args.count:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        faces = fid.detect(frame)
        view = frame.copy()

        if len(faces) == 1:
            x, y, w, h = map(int, faces[0][:4])
            cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if time.time() - last > 0.4:
                emb, crop = fid.embed(frame, faces[0])
                new_embs.append(emb)
                cv2.imwrite(str(person_dir / f"{name}_{int(time.time()*1000)}.jpg"), crop)
                last = time.time()
        else:
            msg = "No face" if len(faces) == 0 else "Only ONE person in frame!"
            cv2.putText(view, msg, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        cv2.putText(view, f"{name}: {len(new_embs)}/{args.count}", (10, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        cv2.imshow("Enroll face", view)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    if not new_embs:
        raise SystemExit("Лицо не записано.")

    names += [name] * len(new_embs)
    embs = np.vstack([embs, np.array(new_embs, dtype=np.float32)])
    save_db(names, embs)
    people = sorted(set(names))
    print(f"Готово: '{name}' — {len(new_embs)} снимков. В базе: {', '.join(people)}")


if __name__ == "__main__":
    main()
