from src.ui.logic.login import LoginWindow
from src.ui.logic.admin import AdminWindow
from src.db.db_interface import DBInterface
from src.services.auth_service import AuthService
from PyQt6.QtWidgets import QApplication

import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    database = DBInterface("src/db/inventory.db")
    auth = AuthService()

    window = AdminWindow(database)
    #window = LoginWindow(auth, database)
    window.show()
    sys.exit(app.exec())