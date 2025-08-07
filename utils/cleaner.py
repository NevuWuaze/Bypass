import os
import shutil
import psutil
import logging
from typing import List

class EmulatorCleaner:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def kill_emulator_processes(self, process_names: List[str]) -> bool:
        """
        Kill emulator processes if they are running
        """
        try:
            killed = False
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if proc.info['name'] in process_names:
                        proc.kill()
                        self.logger.info(f"Killed process: {proc.info['name']} (PID: {proc.info['pid']})")
                        killed = True
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            return killed
        except Exception as e:
            self.logger.error(f"Error killing processes: {str(e)}")
            return False

    def clean_emulator_cache(self, emulator_name: str, install_path: str) -> bool:
        """
        Clean emulator cache and logs
        """
        try:
            # Common cache and log paths for different emulators
            cache_paths = {
                "BlueStacks": [
                    os.path.join(install_path, "Logs"),
                    os.path.join(install_path, "Cache")
                ],
                "LDPlayer": [
                    os.path.join(install_path, "cache"),
                    os.path.join(install_path, "logs")
                ],
                "NoxPlayer": [
                    os.path.join(install_path, "cache"),
                    os.path.join(install_path, "logs")
                ],
                "MEmu Play": [
                    os.path.join(install_path, "cache"),
                    os.path.join(install_path, "logs")
                ],
                "Gameloop": [
                    os.path.join(install_path, "Logs"),
                    os.path.join(install_path, "Cache")
                ],
                "Genymotion": [
                    os.path.join(install_path, "logs")
                ],
                "Android Studio Emulator": [
                    os.path.join(install_path, "emulator", "cache"),
                    os.path.join(install_path, ".android", "avd", "*.avd", "cache")
                ]
            }
            
            paths_to_clean = cache_paths.get(emulator_name, [])
            
            for path in paths_to_clean:
                if "*" in path:
                    # Handle wildcard paths
                    base_path = path[:path.index("*")]
                    if os.path.exists(base_path):
                        for item in os.listdir(base_path):
                            item_path = os.path.join(base_path, item)
                            if os.path.isdir(item_path) and "cache" in item.lower():
                                try:
                                    shutil.rmtree(item_path)
                                    self.logger.info(f"Cleaned cache: {item_path}")
                                except Exception as e:
                                    self.logger.error(f"Failed to clean {item_path}: {str(e)}")
                elif os.path.exists(path):
                    try:
                        if os.path.isdir(path):
                            shutil.rmtree(path)
                        else:
                            os.remove(path)
                        self.logger.info(f"Cleaned: {path}")
                    except Exception as e:
                        self.logger.error(f"Failed to clean {path}: {str(e)}")
            
            return True
        except Exception as e:
            self.logger.error(f"Error cleaning emulator cache: {str(e)}")
            return False

    def clean_emulator_data(self, emulator_name: str, install_path: str) -> bool:
        """
        Clean emulator data that might reveal it's running on PC
        """
        try:
            # Paths to files that might reveal emulator usage
            data_paths = {
                "BlueStacks": [
                    os.path.join(install_path, "bluestacks.conf"),
                    os.path.join(install_path, "system.prop")
                ],
                "LDPlayer": [
                    os.path.join(install_path, "config", "build.prop"),
                    os.path.join(install_path, "config", "init.rc")
                ],
                "NoxPlayer": [
                    os.path.join(install_path, "BstSharedFolder", "nox_detect.log"),
                    os.path.join(install_path, "conf", "nox.conf")
                ]
            }
            
            paths_to_clean = data_paths.get(emulator_name, [])
            
            for path in paths_to_clean:
                if os.path.exists(path):
                    try:
                        if os.path.isdir(path):
                            shutil.rmtree(path)
                        else:
                            os.remove(path)
                        self.logger.info(f"Cleaned data: {path}")
                    except Exception as e:
                        self.logger.error(f"Failed to clean {path}: {str(e)}")
            
            return True
        except Exception as e:
            self.logger.error(f"Error cleaning emulator data: {str(e)}")
            return False
