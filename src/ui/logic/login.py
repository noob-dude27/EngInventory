from PyQt6.QtWidgets import QMainWindow
from src.ui.conv.login_conv import Ui_MainWindow
from src.ui.logic.register import RegisterWindow
from src.ui.logic.admin import AdminWindow

class LoginWindow(QMainWindow):
    def __init__(self, auth, database):
        super().__init__()
        self.auth = auth
        self.database = database
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.initialize_ui()

    def initialize_ui(self):
        self.connect_signals()

    def connect_signals(self):
        self.ui.login_btn.clicked.connect(self.login)
        self.ui.register_btn.clicked.connect(self.open_register_window)

    def login(self):
        # NOTE: Add graceful error outputs
        name = self.ui.name_inp.text()
        password = self.ui.password_inp.text()
        reference_no = self.ui.reference_no_inp.text()

        # returns (user_id, name, role, password, reference_no)
        stored = self.database.users.get_user_by_login(name, reference_no)

        if stored is None:
            self.ui.status_txt.setText("Invalid credentials")
            return False

        stored_role = stored[2]
        stored_password = stored[3]

        if not self.auth.verify_password(password, stored_password):
            self.ui.status_txt.setText("Invalid credentials")
            return False

        if stored_role == "ADMIN":
            self.open_admin_window()
        else:
            self.open_user_window()

    def open_admin_window(self):
        self.admin_window =  AdminWindow(
            self.database
        )
        self.admin_window.show()
        self.hide()

    def open_user_window(self):
        pass
        
    def open_register_window(self):
        self.register_window = RegisterWindow(self, self.auth, self.database)
        self.register_window.exec()