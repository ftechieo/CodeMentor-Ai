@echo off
title CodeMentor AI - Setup and Launch
cd /d "%~dp0backend"

echo ============================================
echo   CodeMentor AI - Starting Up
echo ============================================
echo.

if not exist venv (
    echo [1/3] Creating virtual environment ...
    python -m venv venv
    if errorlevel 1 (
        echo.
        echo ERROR: Could not create a virtual environment.
        echo Make sure Python is installed and added to PATH, then try again.
        pause
        exit /b 1
    )
) else (
    echo [1/3] Virtual environment already exists, skipping creation.
)

call venv\Scripts\activate.bat

echo [2/3] Installing/checking dependencies ...
pip install -r requirements.txt --quiet --disable-pip-version-check
if errorlevel 1 (
    echo.
    echo ERROR: Dependency installation failed. Check your internet connection.
    pause
    exit /b 1
)

if not exist .env (
    echo.
    echo ERROR: .env file is missing from the backend folder.
    echo Copy .env.example to .env and add your OPENROUTER_API_KEY.
    pause
    exit /b 1
)

echo [3/3] Launching server ...
echo.
echo The app will open in your browser automatically.
echo Keep THIS window open while using CodeMentor AI.
echo Close this window (or press Ctrl+C) to stop the server.
echo ============================================
echo.

REM Open the browser after giving Flask a couple seconds to start
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:5000"

python app.py

pause
