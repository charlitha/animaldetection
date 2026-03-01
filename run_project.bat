@echo off
echo Starting Wild Animal Detection System (Lightweight Mode)...
echo.

if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

echo [INFO] Activating virtual environment...
call venv\Scripts\activate

echo [INFO] Installing dependencies (No TensorFlow)...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b
)

echo.
echo [INFO] Downloading Lightweight Model...
python download_resources.py

echo.
echo [INFO] Running Main Application...
python main.py

echo.
echo Application closed.
pause
