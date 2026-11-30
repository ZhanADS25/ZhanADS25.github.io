@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "MODEL=yolov8n.pt"
set "CONF=0.5"
if exist "models\world_custom.pt" (
  set "MODEL=models\world_custom.pt"
  set "CONF=0.15"
)
echo Model: %MODEL%   (q = stop, s = screenshot)
".venv\Scripts\python.exe" src\detect_webcam.py --model "%MODEL%" --conf %CONF% --faces %*
pause
