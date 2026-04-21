@echo off
title Build AutoClicker Ultra Installer
py -m pip install --upgrade pip
py -m pip install -r requirements.txt

echo.
echo Building EXE first...
py -m PyInstaller --onefile --console --icon=app_icon.ico --name AutoClickerUltra autoclicker_python_app.py

if not exist "dist\AutoClickerUltra.exe" (
  echo Build failed.
  pause
  exit /b 1
)

echo.
echo Building installer...
if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
  "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
) else (
  echo Inno Setup 6 not found automatically.
  echo Install it, then compile installer.iss manually.
)
pause
