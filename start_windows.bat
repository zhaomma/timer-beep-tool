@echo off
cls

:: Set character encoding
chcp 65001 >nul

:: Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found. Please install Python 3.6 or higher first.
    echo Download from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

:: Check required modules
 echo Checking dependencies...
python -c "import winsound, ctypes, os, datetime" >nul 2>&1
if %errorlevel% neq 0 (
    echo Warning: Required modules may not be available.
    echo Program will start, but some features may not work properly.
)

:: Run the timer beep tool
echo Starting Timer Beep Tool...
echo Function: Plays sound at specified intervals
 echo Sound duration: 2 seconds
 echo Note: If no sound is heard, check system volume and speaker settings.
 echo Press Ctrl+C to exit at any time.
python timer_beep_tool.py

:: Handle errors
if %errorlevel% neq 0 (
    echo Program exited with error code: %errorlevel%
    echo Try the following solutions:
    echo 1. Ensure Python 3.6+ is installed
    echo 2. Check system volume and speaker settings
    echo 3. Run this script as administrator
    pause
    exit /b %errorlevel%
)

:: Exit normally
echo Program exited normally.
pause