import os
import platform
from typing import Dict, List

class EmulatorDetector:
    def __init__(self):
        self.emulators = {
            "BlueStacks": {
                "paths": [
                    "C:\\ProgramData\\BlueStacks",
                    "C:\\Program Files\\BlueStacks",
                    "C:\\Program Files (x86)\\BlueStacks",
                    "C:\\Users\\{}\\AppData\\Roaming\\BlueStacks".format(os.getlogin())
                ],
                "process_names": ["HD-Player.exe", "Bluestacks.exe"],
                "bypass_script": "bypass/bluestacks.bat"
            },
            "LDPlayer": {
                "paths": [
                    "C:\\LDPlayer",
                    "C:\\Program Files\\LDPlayer",
                    "C:\\Program Files (x86)\\LDPlayer"
                ],
                "process_names": ["ldplayer.exe", "ldconsole.exe"],
                "bypass_script": "bypass/ldplayer.bat"
            },
            "NoxPlayer": {
                "paths": [
                    "C:\\Program Files\\Nox",
                    "C:\\Program Files (x86)\\Nox",
                    "C:\\Users\\{}\\AppData\\Roaming\\Nox".format(os.getlogin())
                ],
                "process_names": ["Nox.exe", "NoxApp.exe"],
                "bypass_script": "bypass/noxplayer.bat"
            },
            "MEmu Play": {
                "paths": [
                    "C:\\Program Files\\MEmu",
                    "C:\\Program Files (x86)\\MEmu"
                ],
                "process_names": ["MEmu.exe", "MEmuHeadless.exe"],
                "bypass_script": "bypass/memu.bat"
            },
            "Gameloop": {
                "paths": [
                    "C:\\Program Files\\TxGameAssistant",
                    "C:\\Program Files (x86)\\TxGameAssistant"
                ],
                "process_names": ["AndroidEmulator.exe", "GameLoop.exe"],
                "bypass_script": "bypass/gameloop.bat"
            },
            "Genymotion": {
                "paths": [
                    "C:\\Program Files\\Genymobile\\Genymotion",
                    "C:\\Program Files (x86)\\Genymobile\\Genymotion"
                ],
                "process_names": ["genymotion.exe", "player.exe"],
                "bypass_script": "bypass/genymotion.bat"
            },
            "Android Studio Emulator": {
                "paths": [
                    "C:\\Users\\{}\\AppData\\Local\\Android\\Sdk".format(os.getlogin()),
                    "C:\\Android\\android-sdk"
                ],
                "process_names": ["emulator.exe", "qemu-system-x86_64.exe"],
                "bypass_script": "bypass/androidstudio.bat"
            }
        }

    def detect_installed_emulators(self) -> Dict[str, str]:
        """
        Detect installed emulators by checking if their installation paths exist
        Returns a dictionary with emulator names and their installation paths
        """
        installed_emulators = {}
        
        for emulator_name, emulator_info in self.emulators.items():
            for path in emulator_info["paths"]:
                if os.path.exists(path):
                    installed_emulators[emulator_name] = path
                    break
                    
        return installed_emulators

    def get_emulator_info(self, emulator_name: str) -> dict:
        """
        Get information about a specific emulator
        """
        return self.emulators.get(emulator_name, {})

    def get_all_emulators(self) -> List[str]:
        """
        Get list of all supported emulators
        """
        return list(self.emulators.keys())
