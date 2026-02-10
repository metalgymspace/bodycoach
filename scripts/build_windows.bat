@echo off
REM Build script for Windows
REM This script creates a standalone executable for BodyCoach

setlocal

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo Pip is not installed or not in PATH
    exit /b 1
)

REM Install PyInstaller if not already installed
pip list | findstr PyInstaller >nul
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

REM Install project dependencies
echo Installing dependencies...
pip install -r ..\requirements.txt

REM Create build directory
if not exist "build" mkdir build
cd build

REM Build the application
echo Building BodyCoach...
pyinstaller --name BodyCoach --windowed --onedir ^
    --add-data "..\app;qml" ^
    --add-data "..\resources;resources" ^
    ..\app\main.py

if errorlevel 1 (
    echo Build failed
    exit /b 1
)

echo Build completed successfully!
echo Executable is located at: dist\BodyCoach\BodyCoach.exe
pause