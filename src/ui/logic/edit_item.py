from PyQt6.QtWidgets import QDialog
from src.ui.conv.edit_item_conv import Ui_Dialog

class EditItemWindow(QDialog):
    def __init__(self, parent, database):
        super().__init__(parent)
        self.database = database
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.initialize_ui()
        self.connect_signals()

    def initialize_ui(self):
        # Configure your tables, labels, etc.
        categories = self.database.categories.get_categories()

        for category in categories:
            self.ui.category_inp.addItem(category[1])

    def connect_signals(self):
        # Connect buttons to methods
        # Example:
        # self.ui.refreshButton.clicked.connect(self.refresh_data)
        self.ui.save_btn.clicked.connect(self.capture_information)

    def capture_information(self):
        name = self.ui.name_inp.text()
        category = self.ui.category_inp.currentText()
        manufacturer = self.ui.manufacturer_inp.text()
        model = self.ui.model_inp.text()
        img_location = self.ui.img_path_inp.text()

        new_item = [name, category, manufacturer, model, img_location]
        for index, value in enumerate(new_item):
            if not value:
                new_item[index] = None

        category_id = self.database.categories.get_category_id(category)
        new_item[1] = category_id

        self.database.items.add_item(
            new_item[0], new_item[1], new_item[2], new_item[3], new_item[4]
        )

        return self.close()