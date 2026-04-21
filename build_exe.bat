@echo off
title Build AutoClicker Ultra
py -m pip install --upgrade pip
py -m pip install -r requirements.txt

echo.
echo Building test EXE with console...
py -m PyInstaller --onefile --console --icon=app_icon.ico --name AutoClickerUltra autoclicker_python_app.py

echo.
echo Test this file first:
echo dist\AutoClickerUltra.exe
echo.
echo If it works and you want no console, replace --console with --windowed.
pause
