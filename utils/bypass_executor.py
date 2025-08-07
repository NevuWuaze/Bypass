import os
import subprocess
import logging
from typing import Dict

class BypassExecutor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def execute_bypass_script(self, script_path: str) -> bool:
        """
        Execute a bypass script
        """
        try:
            if not os.path.exists(script_path):
                self.logger.error(f"Bypass script not found: {script_path}")
                return False
                
            # Determine script type and execute accordingly
            if script_path.endswith('.bat'):
                result = subprocess.run([script_path], shell=True, capture_output=True, text=True)
            elif script_path.endswith('.ps1'):
                result = subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File', script_path], 
                                      capture_output=True, text=True)
            else:
                self.logger.error(f"Unsupported script type: {script_path}")
                return False
                
            if result.returncode == 0:
                self.logger.info(f"Bypass script executed successfully: {script_path}")
                self.logger.info(f"Output: {result.stdout}")
                return True
            else:
                self.logger.error(f"Bypass script failed: {script_path}")
                self.logger.error(f"Error: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error executing bypass script: {str(e)}")
            return False
            
    def apply_bypass(self, emulator_name: str, emulator_info: Dict) -> bool:
        """
        Apply bypass for a specific emulator
        """
        try:
            script_path = emulator_info.get("bypass_script", "")
            
            if not script_path:
                self.logger.error(f"No bypass script defined for {emulator_name}")
                return False
                
            if not os.path.exists(script_path):
                self.logger.error(f"Bypass script not found: {script_path}")
                return False
                
            self.logger.info(f"Applying bypass for {emulator_name} using {script_path}")
            return self.execute_bypass_script(script_path)
            
        except Exception as e:
            self.logger.error(f"Error applying bypass for {emulator_name}: {str(e)}")
            return False
