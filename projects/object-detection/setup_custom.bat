@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist logs mkdir logs
if not exist models mkdir models
set "VPY=.venv\Scripts\python.exe"

echo ===== [1/3] Face models (YuNet + SFace, ~38 MB) =====
if not exist "models\face_detection_yunet_2023mar.onnx" curl -L --fail --retry 10 --retry-all-errors -C - -o "models\face_detection_yunet_2023mar.onnx" https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx
if not exist "models\face_recognition_sface_2021dec.onnx" (
  curl -L --fail --retry 10 --retry-all-errors -C - -o "models\sface.part" https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx
  if not errorlevel 1 move /y "models\sface.part" "models\face_recognition_sface_2021dec.onnx" >nul
)
if exist "models\face_recognition_sface_2021dec.onnx" (echo FACE MODELS OK> logs\faces_ready.txt) else (echo ERROR: face models not downloaded - run again)

echo ===== [2/3] CLIP for YOLO-World =====
"%VPY%" -m pip install --retries 10 --timeout 60 ftfy regex "https://github.com/ultralytics/CLIP/archive/refs/heads/main.zip"

echo ===== [3/3] YOLO-World model with classes.txt (first time downloads ~370 MB) =====
"%VPY%" src\make_world_model.py
if exist "models\world_custom.pt" (echo WORLD MODEL OK> logs\world_ready.txt) else (echo ERROR: world model not created - run again)
echo ===== SETUP CUSTOM DONE =====
pause
