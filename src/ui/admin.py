from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QLabel
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from src.ui.conv.admin_conv import Ui_MainWindow
from src.ui.edit_item import edit_item_window
from src.ui.edit_asset import edit_asset_window

PLACEHOLDER_IMAGE = "assets/icons/placeholder.png"

class admin_window(QMainWindow):
    def __init__(self, app_manager):
        super().__init__()

        self.app = app_manager

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.initialize_ui()
        self.connect_signals()

    def initialize_ui(self):
        # Configure your tables, labels, etc.
        self.populate_inventory_items()

    def connect_signals(self):
        self.ui.items_tbl.itemSelectionChanged.connect(self.populate_inventory_assets)
        self.ui.assets_tbl.itemSelectionChanged.connect(self.populate_asset_description)
        self.ui.new_item_btn.clicked.connect(self.open_edit_item_window)
        self.ui.asset_add_btn.clicked.connect(self.open_edit_asset_window)

    # Clean this
    def populate_inventory_items(self):
        items = self.app.get_items()
        table = self.ui.items_tbl

        table.setSortingEnabled(False)
        table.setRowCount(len(items))

        # Temporary!
        for row_index, item in enumerate(items):
        # Populate the text columns
            for column_index, value in enumerate(item):
                cell = QTableWidgetItem(
                    None if value is None else str(value)
                )
                table.setItem(row_index, column_index, cell)

            # Create and insert the placeholder image
            pixmap = QPixmap(PLACEHOLDER_IMAGE)

            image_label = QLabel()
            image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            image_label.setPixmap(
                pixmap.scaled(
                    80, 80,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

            table.setCellWidget(row_index, 5, image_label)

        table.setSortingEnabled(True)
        table.setRowHeight(row_index, 90) if items else None

    # Clean this
    def populate_inventory_assets(self):
        self.ui.asset_add_btn.setEnabled(True)
        self.ui.asset_del_btn.setEnabled(True)

        table = self.ui.items_tbl
        row = table.currentRow()
        row_data = []

        self.clear_assets()

        for col in range(table.columnCount()):
            item = table.item(row, col)
            row_data.append(item.text() if item else None)

        assets = self.app.get_assets(int(row_data[0]))
        assets_basic_info = []
        for asset in assets:
            basic_info = (asset[0], asset[2], asset[3], asset[6])
            assets_basic_info.append(basic_info)

        assets_table = self.ui.assets_tbl
        assets_table.setSortingEnabled(False)
        assets_table.setRowCount(len(assets))

        assets_table.clearContents()
        # Temporary!
        for row_index, item in enumerate(assets_basic_info):
        # Populate the text columns
            for column_index, value in enumerate(item):
                cell = QTableWidgetItem(
                    None if value is None else str(value)
                )
                assets_table.setItem(row_index, column_index, cell)

        self.ui.item_name_lbl.setText(row_data[1])

    # Clean this
    def populate_asset_description(self):
        table = self.ui.assets_tbl
        row_data = []
        row = table.currentRow()

        asset_desc_table = self.ui.asset_desc_tbl
        asset_desc_table.setSortingEnabled(False)
        asset_desc_table.clearContents()

        for col in range(table.columnCount()):
            item = table.item(row, col)
            row_data.append(item.text() if item else None)

        asset = self.app.get_asset(row_data[0])

        for row_index, value in enumerate(asset):
            cell = QTableWidgetItem(
                None if value is None else str(value)
            )
            asset_desc_table.setItem(row_index, 0, cell)

        table.setSortingEnabled(True)

        self.ui.asset_id_lbl.setText(row_data[1])

    # Clean this
    def clear_assets(self):
        self.ui.asset_desc_tbl.clearContents()
        self.ui.assets_tbl.clearContents()
        self.ui.item_name_lbl.clear()
        self.ui.asset_id_lbl.clear()

    def open_edit_item_window(self):
        self.edit_item_window = edit_item_window(self.app, self)
        self.edit_item_window.exec()
        self.populate_inventory_items()

    def open_edit_asset_window(self):
        row = self.ui.items_tbl.currentRow()
        item_id = self.ui.items_tbl.item(row, 0).text()
        item_name= self.ui.items_tbl.item(row, 1).text()
        item_model= self.ui.items_tbl.item(row, 4).text()

        self.edit_asset_window = edit_asset_window(self.app, item_id, item_name, item_model, self)
        self.edit_asset_window.exec()

        self.populate_inventory_assets()