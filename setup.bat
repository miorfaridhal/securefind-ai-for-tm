@echo off
REM SecureFind AI - Windows Setup Script
REM This script automates the setup process for the SecureFind AI application

echo.
echo ============================================================
echo    SecureFind AI - Windows Setup Script
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python found:
python --version
echo.

REM Create virtual environment
echo [STEP 1] Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)

echo [OK] Virtual environment created
echo.

REM Activate virtual environment
echo [STEP 2] Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo [STEP 3] Upgrading pip...
python -m pip install --upgrade pip --quiet

REM Install requirements
echo [STEP 4] Installing dependencies...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [OK] Dependencies installed successfully
echo.

REM Create .env file if it doesn't exist
if not exist .env (
    echo [STEP 5] Creating .env file...
    copy .env.example .env >nul
    echo [OK] .env file created
    echo.
    echo ============================================================
    echo  IMPORTANT: Edit .env and add your ANTHROPIC_API_KEY
    echo ============================================================
) else (
    echo [INFO] .env file already exists
)

echo.
echo ============================================================
echo  Setup Complete!
echo ============================================================
echo.
echo Next steps:
echo 1. Edit .env file and add your ANTHROPIC_API_KEY
echo 2. Activate the virtual environment:
echo    venv\Scripts\activate
echo 3. Run the application:
echo    streamlit run securefind_ai.py
echo.
echo ============================================================
echo.
pause
