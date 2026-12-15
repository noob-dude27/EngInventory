from PyQt6.QtWidgets import QDialog
from src.ui.conv.edit_asset_conv import Ui_Dialog

class edit_asset_window(QDialog):
    def __init__(self, app_manager, item_id, item_name, item_model, parent=None):
        super().__init__(parent)

        self.app = app_manager
        self.item_id = item_id
        self.item_name = item_name
        self.item_model = item_model

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.initialize_ui()
        self.connect_signals()

    def initialize_ui(self):
        self.ui.item_id.setText(self.item_id) 
        self.ui.item_name.setText(self.item_name)
        self.ui.item_model.setText(self.item_model)

        choices = ("GOOD", "DAMAGED", "DEFECTIVE")
        self.ui.asset_condition_inp.addItems(choices)

    def connect_signals(self):
        self.ui.save_btn.clicked.connect(self.capture_information)

    def capture_information(self):
        serial_no = self.ui.asset_serial_no_inp.text()
        condition = self.ui.asset_condition_inp.currentText()
        storage_location = self.ui.asset_storage_inp.text()
        date_acquired = self.ui.asset_date_inp.text()
        
        new_asset = (self.item_id, serial_no, condition, storage_location, date_acquired)

        print(new_asset)

        self.app.insert_new_asset(new_asset)

        return self.close()