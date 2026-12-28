@echo off
REM ============================================================
REM  Builds Sidecar.exe from sidecar.py.
REM  Double-click this file on the Windows computer.
REM  "build.bat console" builds a version that shows errors.
REM ============================================================
cd /d "%~dp0"

set MODE=--windowed
if /I "%~1"=="console" set MODE=--console

echo.
echo === Sidecar build ===
echo.

REM 1. Warn if the app still points at the simulator
findstr /R /C:"^robot.setServer(" sidecar.py >nul
if %errorlevel%==0 (
  echo WARNING: sidecar.py is set to the SIMULATOR ^(127.0.0.1^).
  echo The exe will NOT talk to the real robot.
  echo Fix: comment out setServer, use setServerTeam^(8243^), then run this again.
  echo.
  choice /M "Build anyway"
  if errorlevel 2 exit /b 1
)

REM 2. First time only: make the .venv with Python 3.13
if not exist ".venv\Scripts\python.exe" (
  echo Making .venv with Python 3.13 ^(first time only^)...
  py -3.13 -m venv .venv
  if errorlevel 1 (
    echo.
    echo Could not find Python 3.13. Install it from python.org, then run this again.
    pause
    exit /b 1
  )
)

REM 3. Install or update packages
echo Installing packages...
".venv\Scripts\python.exe" -m pip install --quiet --upgrade pip
".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt pyinstaller
if errorlevel 1 (
  echo pip install failed. Is this computer on the internet?
  pause
  exit /b 1
)

REM 4. Build
echo Building Sidecar.exe ^(takes a minute^)...
".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --log-level WARN ^
  --onedir %MODE% --name Sidecar ^
  --collect-all cmu_graphics --collect-all ntcore ^
  --collect-all wpiutil --collect-all wpinet ^
  --add-data ".venv\Lib\site-packages\native;native" ^
  sidecar.py
if errorlevel 1 (
  echo.
  echo Build failed. Scroll up for the error.
  pause
  exit /b 1
)

echo.
echo Done! The app is here: %cd%\dist\Sidecar\Sidecar.exe
echo Copy the whole dist\Sidecar folder to the driver station laptop.
explorer "dist\Sidecar"
pause
