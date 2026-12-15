from PyQt6.QtWidgets import QApplication, QMainWindow
from src.ui.conv.login_conv import Ui_MainWindow
from src.ui.register import register_window

class edit_item_window(QMainWindow):
    def __init__(self, app_manager):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.initialize_ui()
        self.connect_signals()

        self.app = app_manager

    def initialize_ui(self):
        # Configure your tables, labels, etc.
        pass

    def connect_signals(self):
        # Connect buttons to methods
        # Example:
        # self.ui.refreshButton.clicked.connect(self.refresh_data)
        pass

if __name__ == "__main__":
    pass