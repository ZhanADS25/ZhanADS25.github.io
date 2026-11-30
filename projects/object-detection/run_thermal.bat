@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Thermal-style detection: press q in the camera window to stop, s to save a screenshot.
".venv\Scripts\python.exe" src\detect_webcam.py --thermal
pause
