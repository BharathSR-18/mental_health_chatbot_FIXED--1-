@echo off
echo ============================================
echo   Mental Health Chatbot - Auto Setup
echo ============================================
echo.

where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Install from https://python.org
    pause
    exit /b
)

echo [1/3] Installing packages (takes about 30 seconds)...
python -m ensurepip --upgrade >nul 2>&1
python -m pip install flask scikit-learn pandas joblib scipy werkzeug anthropic --quiet
if %errorlevel% neq 0 (
    echo ERROR: Package install failed. Check your internet connection.
    pause
    exit /b
)
echo       Done!

echo [2/3] Training the AI model (about 10 seconds)...
python train_model.py
if %errorlevel% neq 0 (
    echo ERROR: Training failed.
    pause
    exit /b
)
echo       Done!

echo [3/3] Starting the app...
echo.
echo ============================================
echo   OPEN YOUR BROWSER AND GO TO:
echo   http://127.0.0.1:5000
echo.
echo   Press Ctrl+C here to stop the app
echo ============================================
echo.
python app.py
pause
