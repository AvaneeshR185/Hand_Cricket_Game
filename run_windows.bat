@echo off
setlocal enabledelayedexpansion

echo =========================================
echo   Cricket Game Launcher (.BAT Version)
echo =========================================

REM Name of the virtual environment folder
set VENV=.venv_cricket

echo Checking for virtual environment...

IF NOT EXIST %VENV% (
    echo Creating virtual environment %VENV%...
    python -m venv %VENV%
)

echo Activating virtual environment...
call %VENV%\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

echo Installing required packages (pyttsx3, pygame)...
python -m pip install pyttsx3 pygame

echo.
echo =========================================
echo Running CricketGame.py
echo =========================================
python -u CricketGame.py

echo.
echo Deactivating virtual environment...
call deactivate.bat 2>nul

echo =========================================
echo Script finished.
echo =========================================
pause
