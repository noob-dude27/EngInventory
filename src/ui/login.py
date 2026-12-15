from PyQt6.QtWidgets import QApplication, QMainWindow
from src.ui.conv.login_conv import Ui_MainWindow
from src.ui.register import register_window

class login_window(QMainWindow):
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
        self.ui.register_btn.clicked.connect(self.open_register)
        self.ui.login_btn.clicked.connect(self.login)

    def open_register(self):
        self.register_window = register_window(self.app, self)
        self.register_window.exec()

    def login(self):
        name = self.ui.name_inp.text()
        password = self.ui.password_inp.text()
        reference_number = self.ui.reference_no_inp.text()
        data = (name, password, reference_number)
        result = self.app.login(data)

        if result:
            self.close()
        else:
            self.ui.status_txt.setText("Invalid credentials! Try again.")

if __name__ == "__main__":
    pass