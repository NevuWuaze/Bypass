import sys
import os
import logging
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QListWidget, QTextEdit, QStackedWidget, 
    QToolTip, QMessageBox, QGroupBox, QGridLayout
)
from PyQt5.QtGui import QIcon, QFont, QColor, QPalette
from PyQt5.QtCore import Qt, QSize, pyqtSignal, QObject
from core.emulator_detector import EmulatorDetector
from utils.cleaner import EmulatorCleaner
from utils.bypass_executor import BypassExecutor

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LogHandler(QObject):
    new_log = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        
    def emit(self, record):
        msg = self.format(record)
        self.new_log.emit(msg)
        
    def format(self, record):
        return f"[{record.levelname}] {record.getMessage()}"

class BypassTool(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Android Emulator Bypass Tool")
        self.setGeometry(100, 100, 900, 600)
        
        # Check if logo exists, if not create a simple one
        if not os.path.exists("assets/logo.png"):
            self.create_simple_logo()
            
        self.setWindowIcon(QIcon("assets/logo.png"))
        
        # Initialize components
        self.detector = EmulatorDetector()
        self.cleaner = EmulatorCleaner()
        self.bypass_executor = BypassExecutor()
        
        # Set up logging handler
        self.log_handler = LogHandler()
        self.log_handler.new_log.connect(self.update_log)
        
        # Add logger handlers
        logger.addHandler(logging.StreamHandler())
        logger.addHandler(self.log_handler)
        
        self.initUI()
        self.detect_emulators()

    def create_simple_logo(self):
        """
        Create a simple logo if one doesn't exist
        """
        try:
            # Create a simple text-based logo
            logo_content = """BYPASS
TOOL"""
            
            with open("assets/logo.txt", "w") as f:
                f.write(logo_content)
        except Exception as e:
            logger.error(f"Failed to create logo: {str(e)}")

    def initUI(self):
        # Set dark theme palette
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(30, 30, 30))
        palette.setColor(QPalette.WindowText, Qt.white)
        palette.setColor(QPalette.Base, QColor(25, 25, 25))
        palette.setColor(QPalette.AlternateBase, QColor(53, 53, 53))
        palette.setColor(QPalette.ToolTipBase, Qt.white)
        palette.setColor(QPalette.ToolTipText, Qt.white)
        palette.setColor(QPalette.Text, Qt.white)
        palette.setColor(QPalette.Button, QColor(53, 53, 53))
        palette.setColor(QPalette.ButtonText, Qt.white)
        palette.setColor(QPalette.BrightText, Qt.red)
        palette.setColor(QPalette.Highlight, QColor(142, 45, 197).lighter())
        palette.setColor(QPalette.HighlightedText, Qt.black)
        self.setPalette(palette)

        # Main container widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        # Main layout
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)

        # Sidebar
        sidebar = QWidget()
        sidebar.setFixedWidth(200)
        sidebar_layout = QVBoxLayout()
        sidebar.setLayout(sidebar_layout)

        # Logo placeholder
        logo_label = QLabel("BYPASS TOOL")
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setFont(QFont("Arial", 16, QFont.Bold))
        sidebar_layout.addWidget(logo_label)

        sidebar_layout.addStretch()

        main_layout.addWidget(sidebar)

        # Content area
        content_area = QWidget()
        content_layout = QVBoxLayout()
        content_area.setLayout(content_layout)

        # Title label
        title_label = QLabel("Android Emulator Bypass Tool")
        title_label.setFont(QFont("Arial", 16))
        title_label.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(title_label)

        # Create emulator cleaner section
        self.create_cleaner_section(content_layout)
        
        # Create bypass section
        self.create_bypass_section(content_layout)

        # Logs area
        logs_group = QGroupBox("Logs")
        logs_layout = QVBoxLayout()
        logs_group.setLayout(logs_layout)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        logs_layout.addWidget(self.log_text)
        
        content_layout.addWidget(logs_group)

        main_layout.addWidget(content_area)

    def create_cleaner_section(self, parent_layout):
        """
        Create the emulator cleaner section
        """
        cleaner_group = QGroupBox("Limpiador de Emuladores")
        cleaner_layout = QVBoxLayout()
        cleaner_group.setLayout(cleaner_layout)
        
        # Clean all emulators button
        self.clean_all_button = QPushButton("Limpiar Emuladores")
        self.clean_all_button.setToolTip("Limpiar todos los emuladores detectados")
        self.clean_all_button.clicked.connect(self.clean_all_emulators)
        cleaner_layout.addWidget(self.clean_all_button)
        
        # Emulator list
        self.emulator_list = QListWidget()
        self.emulator_list.setToolTip("Selecciona un emulador para limpiar")
        self.emulator_list.clicked.connect(self.on_emulator_selected)
        cleaner_layout.addWidget(self.emulator_list)
        
        parent_layout.addWidget(cleaner_group)

    def create_bypass_section(self, parent_layout):
        """
        Create the bypass section
        """
        bypass_group = QGroupBox("Bypass Selector")
        bypass_layout = QGridLayout()
        bypass_group.setLayout(bypass_layout)
        
        # Create bypass buttons for each emulator
        self.bypass_buttons = {}
        emulators = self.detector.get_all_emulators()
        row, col = 0, 0
        
        for emulator in emulators:
            button = QPushButton(f"Bypass {emulator}")
            button.setToolTip(f"Aplicar bypass para {emulator}")
            button.setEnabled(False)  # Disabled by default
            button.clicked.connect(lambda checked, e=emulator: self.apply_bypass(e))
            bypass_layout.addWidget(button, row, col)
            
            self.bypass_buttons[emulator] = button
            
            col += 1
            if col > 2:  # 3 columns
                col = 0
                row += 1
        
        parent_layout.addWidget(bypass_group)

    def detect_emulators(self):
        """
        Detect installed emulators and update UI
        """
        logger.info("Detecting installed emulators...")
        self.installed_emulators = self.detector.detect_installed_emulators()
        
        # Update emulator list
        self.emulator_list.clear()
        for emulator_name in self.detector.get_all_emulators():
            self.emulator_list.addItem(emulator_name)
            
        # Update bypass buttons
        for emulator_name, button in self.bypass_buttons.items():
            if emulator_name in self.installed_emulators:
                button.setEnabled(True)
                logger.info(f"{emulator_name} found at {self.installed_emulators[emulator_name]}")
            else:
                button.setEnabled(False)
                button.setText(f"Bypass {emulator_name} (No encontrado)")
                logger.info(f"{emulator_name} not found")

    def on_emulator_selected(self):
        """
        Handle emulator selection from the list
        """
        selected_item = self.emulator_list.currentItem()
        if selected_item:
            emulator_name = selected_item.text()
            if emulator_name in self.installed_emulators:
                logger.info(f"Selected emulator: {emulator_name}")
                logger.info(f"Installation path: {self.installed_emulators[emulator_name]}")

    def clean_all_emulators(self):
        """
        Clean all detected emulators
        """
        logger.info("Starting emulator cleaning process...")
        
        if not self.installed_emulators:
            logger.warning("No emulators detected to clean")
            QMessageBox.information(self, "Info", "No se detectaron emuladores instalados.")
            return
            
        for emulator_name, install_path in self.installed_emulators.items():
            logger.info(f"Cleaning {emulator_name}...")
            
            # Get emulator info
            emulator_info = self.detector.get_emulator_info(emulator_name)
            
            # Kill processes if running
            process_names = emulator_info.get("process_names", [])
            if process_names:
                killed = self.cleaner.kill_emulator_processes(process_names)
                if killed:
                    logger.info(f"Processes for {emulator_name} killed")
            
            # Clean cache
            self.cleaner.clean_emulator_cache(emulator_name, install_path)
            
            # Clean data
            self.cleaner.clean_emulator_data(emulator_name, install_path)
            
        logger.info("Emulator cleaning process completed")
        QMessageBox.information(self, "Success", "Limpieza de emuladores completada.")

    def apply_bypass(self, emulator_name):
        """
        Apply bypass for a specific emulator
        """
        logger.info(f"Applying bypass for {emulator_name}...")
        
        if emulator_name not in self.installed_emulators:
            logger.error(f"Emulator {emulator_name} not detected")
            QMessageBox.warning(self, "Error", f"Emulador {emulator_name} no detectado.")
            return
            
        # Get emulator info
        emulator_info = self.detector.get_emulator_info(emulator_name)
        
        # Check if bypass script exists
        script_path = emulator_info.get("bypass_script", "")
        if not script_path or not os.path.exists(script_path):
            logger.error(f"Bypass script not found for {emulator_name}")
            QMessageBox.warning(self, "Error", "Bypass no encontrado. Por favor, verifica los archivos.")
            return
            
        # Kill processes if running
        process_names = emulator_info.get("process_names", [])
        if process_names:
            killed = self.cleaner.kill_emulator_processes(process_names)
            if killed:
                logger.info(f"Processes for {emulator_name} killed before applying bypass")
        
        # Apply bypass
        success = self.bypass_executor.apply_bypass(emulator_name, emulator_info)
        
        if success:
            logger.info(f"Bypass for {emulator_name} applied successfully")
            QMessageBox.information(self, "Success", f"Bypass aplicado correctamente para {emulator_name}.")
        else:
            logger.error(f"Failed to apply bypass for {emulator_name}")
            QMessageBox.warning(self, "Error", f"Error al aplicar bypass para {emulator_name}.")

    def update_log(self, message):
        """
        Update the log text area with a new message
        """
        self.log_text.append(message)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BypassTool()
    window.show()
    sys.exit(app.exec_())
