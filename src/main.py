import sys
from PyQt6.QtWidgets import QApplication
from src.services.app_manager import app_manager

if __name__ == "__main__":
    app = QApplication(sys.argv)

    manager = app_manager()
    manager.ui.open_admin_window()
    #manager.ui.open_login_window()

    sys.exit(app.exec())