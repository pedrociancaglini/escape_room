@echo off
cd /d "%~dp0"
python main.py --fullscreen %*
if errorlevel 1 pause
