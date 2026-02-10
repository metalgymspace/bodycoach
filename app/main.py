# Main application entry point
import sys
import os
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

# Add the parent directory to the Python path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from ui.qml_loader import QMLLoader
from settings import Settings


def main():
    """Main entry point for the BodyCoach application."""
    app = QGuiApplication(sys.argv)
    
    # Initialize settings
    settings = Settings()
    
    # Load QML interface
    loader = QMLLoader()
    engine = QQmlApplicationEngine()
    
    # Register models and services for QML
    loader.register_types()
    
    # Load main window
    engine.load(loader.get_main_qml())
    
    if not engine.rootObjects():
        sys.exit(-1)
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()