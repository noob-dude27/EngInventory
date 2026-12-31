from PyQt6.QtWidgets import QDialog
from src.ui.conv.register_conv import Ui_Dialog

class RegisterWindow(QDialog):
    def __init__(self, parent, auth, database):
        super().__init__(parent)
        self.auth = auth
        self.database = database
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.initialize_ui()

    def initialize_ui(self):
        self.connect_signals()

    def connect_signals(self):
        self.ui.register_btn.clicked.connect(self.register)
        self.ui.cancel_btn.clicked.connect(self.close)

    def register(self):
        name = self.ui.name_inp.text()
        role = "USER"
        password = self.ui.password_inp.text()
        reference_number = self.ui.reference_no_inp.text()

        confirm_password = self.ui.confirm_password_inp.text()
        if password != confirm_password:
            return False

        hashed_password = self.auth.hash_password(password)
        self.database.users.add_user(name, role, hashed_password, reference_number)

        # If no errors:
        self.ui.status_txt.setText("User registered successfully")