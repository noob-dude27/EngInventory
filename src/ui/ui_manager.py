import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from src.ui.login import login_window
from src.ui.admin import admin_window
from src.ui.user import user_window

class ui_manager:
    def __init__(self, app_manager):
        self.app = app_manager

    def open_login_window(self):
        self.login_window = login_window(self.app)
        self.login_window.show()

    def open_admin_window(self):
        self.admin_window = admin_window(self.app)
        self.admin_window.show()

    def open_user_window(self):
        self.user_window = user_window(self.app)
        self.user_window.show()