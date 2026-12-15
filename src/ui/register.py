from PyQt6.QtWidgets import QDialog
from src.ui.conv.register_conv import Ui_Dialog

class register_window(QDialog):
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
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
        self.ui.register_btn.clicked.connect(self.register)
        self.ui.cancel_btn.clicked.connect(self.close)

    def register(self):
        # TODO:
        name = self.ui.name_inp.text()
        password = self.ui.password_inp.text()
        confirm_password = self.ui.confirm_password_inp.text()
        reference_number = self.ui.reference_no_inp.text()

        # Just a quick string check
        if password != confirm_password:
            self.ui.status_txt.setText("Password and Confirmed Password are different!")
            return

        data = (name, password, reference_number)
        if self.app.register(data):
            self.ui.status_txt.setText("User registered successfully!")