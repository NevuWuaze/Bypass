@echo off
echo Building Android Emulator Bypass Tool...
echo ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.7+ and try again.
    echo Download from https://www.python.org/downloads/
    pause
    exit /b
)

echo Python found. Checking for pip...
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Pip is not installed.
    echo Please install Python with pip and try again.
    pause
    exit /b
)

echo Installing PyInstaller...
pip install pyinstaller
if %errorlevel% neq 0 (
    echo Failed to install PyInstaller.
    echo Please check your internet connection and try again.
    pause
    exit /b
)

echo Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install required packages.
    echo Please check your internet connection and try again.
    pause
    exit /b
)

echo Building executable...
pyinstaller --onefile --windowed --name="AndroidEmulatorBypassTool" main.py
if %errorlevel% neq 0 (
    echo Failed to build executable.
    pause
    exit /b
)

echo.
echo Build completed successfully!
echo Executable is located in the 'dist' folder.
echo.
pause
