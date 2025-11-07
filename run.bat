@echo off
echo ===================================================
echo  Memory Forensics Toolkit - Setup and Execution Tool
echo ===================================================

echo.
echo [*] Checking Python installation...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or later from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [*] Creating virtual environment...
python -m venv venv
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)

call venv\Scripts\activate.bat
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

echo [*] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [*] Installing Memory Forensics Toolkit in development mode...
pip install -e .
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install Memory Forensics Toolkit
    pause
    exit /b 1
)

echo.
echo [*] Setup completed successfully!
echo.
echo To analyze a memory dump, use one of these commands:
echo.
echo 1. Using the test script:
echo    python test_script.py path\to\memory.dmp
echo.
echo 2. Using the installed package:
echo    mftool path\to\memory.dmp --all
echo.
echo 3. For help and more options:
echo    mftool --help
echo.
pause
