# Android Emulator Bypass Tool

A desktop application for bypassing Android emulator detection in games like Free Fire.

## Features

- **Emulator Cleaner**: Clean cache and data from popular Android emulators
- **Bypass Selector**: Apply specific bypasses for each emulator
- **Real-time Logging**: View detailed logs of all operations
- **Modern UI**: Dark-themed interface with intuitive controls

## Supported Emulators

- BlueStacks
- LDPlayer
- NoxPlayer
- MEmu Play
- Gameloop
- Genymotion
- Android Studio Emulator

## Quick Start

### Method 1: Run with Python (Recommended for development)

1. Install Python 3.7 or higher
2. Double-click `run.bat` to automatically install dependencies and start the application

### Method 2: Build Executable (Recommended for distribution)

1. Install Python 3.7 or higher
2. Double-click `build.bat` to create a standalone executable
3. Find the executable in the `dist` folder and run it

## Manual Installation

1. Install Python 3.7 or higher
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python main.py
   ```

2. The tool will automatically detect installed emulators
3. Use "Limpiar Emuladores" to clean emulator data
4. Use the bypass buttons to apply specific bypasses

## Building Executable Manually

To build a standalone executable:

1. Install PyInstaller:
   ```
   pip install pyinstaller
   ```

2. Build the executable:
   ```
   pyinstaller --onefile --windowed main.py
   ```

The executable will be created in the `dist` folder.

## Project Structure

```
/bypass_tool/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── run.bat                 # Run the application with automatic dependency installation
├── build.bat               # Build standalone executable
├── assets/                 # Logos and icons
│   └── logo.txt            # Simple text logo
├── bypass/                 # Bypass scripts
│   ├── bluestacks.bat      # BlueStacks bypass script
│   ├── ldplayer.bat        # LDPlayer bypass script
│   ├── noxplayer.bat       # NoxPlayer bypass script
│   ├── memu.bat            # MEmu Play bypass script
│   ├── gameloop.bat        # Gameloop bypass script
│   ├── genymotion.bat      # Genymotion bypass script
│   └── androidstudio.bat   # Android Studio Emulator bypass script
├── core/                   # Core logic
│   └── emulator_detector.py # Emulator detection logic
├── utils/                  # Utility functions
│   ├── cleaner.py          # Emulator cleaning functions
│   └── bypass_executor.py  # Bypass script execution
└── ui/                     # UI components (future expansion)
```

## How It Works

The application detects installed emulators by checking their default installation paths. For each detected emulator, it provides:

1. **Cleaner Functionality**: Removes cache files, logs, and other data that might reveal emulator usage
2. **Bypass Application**: Executes external scripts that modify emulator properties to bypass detection

## Customization

To add custom bypass logic, modify the `.bat` files in the `bypass/` directory. Each script is executed with administrator privileges when the corresponding bypass button is clicked.

## Disclaimer

This tool is for educational purposes only. Use at your own risk. The developers are not responsible for any consequences arising from the use of this tool.
