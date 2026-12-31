from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QLabel, QWidget
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from src.ui.conv.admin_conv import Ui_MainWindow
from src.ui.logic.edit_item import EditItemWindow
from src.ui.logic.edit_asset import EditAssetWindow
from src.dsa.hash_table import HashTable
from src.dsa.avl import AVLTree
from src.dsa.d3 import Trie
from src.dsa.dsa_sort import dsa_sort
import math

class AdminWindow(QMainWindow):
    def __init__(self, database):
        super().__init__()

        self.database = database
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.initialize_tabs()

    def initialize_tabs(self):
        self.inventory_tab = InventoryManagementTab(
            self.ui,
            self.database,
            self
        )

class InventoryManagementTab:
    ITEMS_PER_PAGE = 4
    PLACEHOLDER_IMAGE = "assets/icons/placeholder.png"

    def __init__(self, ui, database, main_window):
        """Initialize the inventory management tab."""
        self.ui = ui
        self.database = database
        self.main_window = main_window

        self.load_ui()
        self.load_dsa_with_items()
        self.load_dsa_with_assets()

    # universal methods
    def load_ui(self):
        self.ui.assets_layout.setCollapsible(0, False) # assets_browse
        self.ui.assets_layout.setCollapsible(1, True) # assets_desc
        self.connect_signals()
        self.display_item_pages(len(self.database.items.get_items()))
        self.load_items_by_page(1)

        for category in self.database.categories.get_categories():
            category_name = category[1]
            self.ui.categories_combobox.addItem(category_name)

    def load_dsa_with_items(self):
        """Load item records into the DSA structures."""
        self.items_trie = Trie()
        self.items_hash_table = HashTable()
        self.items_avl_tree = AVLTree()

        items = self.database.items.get_clean_items()
                
        for item in items:
            self.items_hash_table.insert(str(item[0]), item)
            self.items_trie.insert(item[1], item[0])
            #self.avl.insert()

    def load_dsa_with_assets(self):
        self.assets_hash_table_by_id = HashTable()
        self.assets_hash_table_by_serial_no = HashTable()

        assets = self.database.assets.get_assets()

        for asset in assets:
            self.assets_hash_table_by_id.insert(str(asset[0]), asset)
            self.assets_hash_table_by_serial_no.insert(asset[2], asset)

    def connect_signals(self):
        """Connect UI signals to their corresponding methods."""
        
        # items
        self.ui.right_page_btn.clicked.connect(lambda: self.navigate_items_table(1))
        self.ui.left_page_btn.clicked.connect(lambda: self.navigate_items_table(-1))
        self.ui.new_item_btn.clicked.connect(self.open_edit_item_window)
        self.ui.item_search_bar.textChanged.connect(self.load_items_by_search)
        self.ui.items_tbl.itemSelectionChanged.connect(self.select_item)
        self.ui.categories_combobox.currentTextChanged.connect(self.load_items_by_search)
        self.ui.sort_by_combobox.currentTextChanged.connect(self.load_items_by_search)

        # assets
        self.ui.assets_tbl.itemSelectionChanged.connect(self.select_asset)
        self.ui.add_assets_btn.clicked.connect(self.open_edit_asset_window)
        self.ui.assets_search_bar.textChanged.connect(self.load_assets_by_search)

    # probably used by other methods too
    def toggle_layout(self, layout, enabled):
        for i in range(layout.count()):
            item = layout.itemAt(i)

            if item.widget():
                item.widget().setEnabled(enabled)

            elif item.layout():
                self.toggle_layout(item.layout(), enabled)

    # ITEMS TABLE
    # items through search
    def search_items(self):
        # NOTE: refactor this
        """Search inventory records using the selected search type."""
        search_type = self.ui.item_search_type_combobox.currentText()
        search_text = self.ui.item_search_bar.text()
        items = []
        
        if search_type == "Name Prefix":
            matches = self.items_trie.autocomplete(search_text)
            # pasted this from somewhere, it works
            for _, item_ids in matches:
                for item_id in item_ids:
                    # NOTE: I should definitely allow to hash numeric values
                    item = self.items_hash_table.retrieve(str(item_id)) 

                    if item is not None:
                        items.append(item)

        elif search_type == "Exact Item ID":
            item = self.items_hash_table.retrieve(search_text)

            if item is not None:
                items.append(item)

        return items

    def filter_items_by_category(self, items, category):
        if category == "All Categories":
            return items

        return [
            item for item in items
            if item[2] == category
        ]

    def sort_items(self, items, sort_by):

        if sort_by == "Item Name A-Z":
            return dsa_sort(items, key=lambda item: item[1])

        elif sort_by == "Item Name Z-A":
            return dsa_sort(items, key=lambda item: item[1], reverse=True)

        elif sort_by == "Category A-Z":
            return dsa_sort(items, key=lambda item: item[2])

        elif sort_by == "Category Z-A":
            return dsa_sort(items, key=lambda item: item[2], reverse=True)

        return items

    def load_items_by_search(self):
        search_text = self.ui.item_search_bar.text().strip()
        if not search_text:
            self.load_items_by_page(int(self.ui.current_page_lbl.text()))
            return

        items = self.search_items()
        self.populate_items_table(items)

    # items through page
    # TODO: FIX PAGE DISPLAY SO THAT IT ACCURATE REFLECTS PAGE 
    def load_items_by_page(self, page):
        items = self.database.items.get_clean_item_per_batch(self.ITEMS_PER_PAGE, page)
        items = self.filter_items_by_category(items, self.ui.categories_combobox.currentText())
        self.sort_items(items, self.ui.sort_by_combobox.currentText())
        self.populate_items_table(items)
    
    def navigate_items_table(self, increment):
        """Navigate between inventory pages."""
        max_page = int(self.ui.total_page_lbl.text())
        current_page = int(self.ui.current_page_lbl.text())
        new_page = current_page + increment

        if 1 <= new_page <= max_page:
            self.ui.current_page_lbl.setText(str(new_page))
            self.load_items_by_page(new_page)

    # display and formatting
    def display_item_pages(self, total_items):
        """Display the total number of pages."""
        total_pages = math.ceil(total_items / self.ITEMS_PER_PAGE)
        self.ui.total_page_lbl.setText(str(total_pages))

    def display_item_thumbnails(self, row_index, image_path):
        """Load and display one inventory item's thumbnail."""
        if image_path is None:
            pixmap = QPixmap(self.PLACEHOLDER_IMAGE)
        else:
            pixmap = QPixmap(image_path)

        # Use the placeholder if the image cannot be loaded
        if pixmap.isNull():
            pixmap = QPixmap(self.PLACEHOLDER_IMAGE)

        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        image_label.setPixmap(
            pixmap.scaled(
                80, 80,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )

        self.ui.items_tbl.setCellWidget(row_index, 5, image_label)
        self.ui.items_tbl.setRowHeight(row_index, 90)
    
    def populate_items_table(self, items):
        """Display inventory records in the inventory table."""
        self.ui.items_tbl.clearSelection()
        self.ui.items_tbl.clearFocus()
        self.ui.items_tbl.setRowCount(len(items))

        for row_index, item in enumerate(items):
            # Load the item's thumbnail once per row
            self.display_item_thumbnails(row_index, item[5])
            # Populate the remaining columns
            for column_index, value in enumerate(item):
                if column_index == 5:
                    continue
                cell = QTableWidgetItem(
                    "N/A" if value is None else str(value)
                )

                cell.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.ui.items_tbl.setItem(row_index, column_index, cell)

    # -- entry point to assets --
    def select_item(self):
        row = self.ui.items_tbl.currentRow()
        item_id = self.ui.items_tbl.item(row, 0).text()
        assets = self.load_assets(item_id)

        self.populate_assets_table(assets)
        self.toggle_layout(self.ui.assets_list_layout, True)

    # ASSETS TABLE
    # all assets
    def load_assets(self, item_id):
        """Retrieve assets associated with an inventory item."""
        assets = self.database.assets.get_assets_by_item_id(int(item_id))
        assets_basic_info = []
        for asset in assets:
            info = (asset[0], asset[2], asset[3], asset[6])
            assets_basic_info.append(info)

        return assets_basic_info

    # assets through search
    def load_assets_by_search(self):
        search_text = self.ui.assets_search_bar.text().strip()
        if not search_text:
            row = self.ui.items_tbl.currentRow()
            assets = self.load_assets(int(self.ui.items_tbl.item(row, 0).text()))
            self.populate_assets_table(assets)
            return

        assets = self.search_assets()
        self.populate_assets_table(assets)

    def search_assets(self):
        # unduplicate tomorrow
        """Search assets belonging to the selected inventory item."""
        search_type = self.ui.assets_search_type_combobox.currentText()
        search_text = self.ui.assets_search_bar.text()

        assets = []
                
        if search_type == "Serial No":
            asset = self.assets_hash_table_by_serial_no.retrieve(search_text)

            if asset is not None:
                info = (asset[0], asset[2], asset[3], asset[6])
                assets.append(info)

        elif search_type == "Asset ID":
            asset = self.assets_hash_table_by_id.retrieve(search_text)

            if asset is not None:
                info = (asset[0], asset[2], asset[3], asset[6])
                assets.append(info)

        return assets

    # display and formatting
    def populate_assets_table(self, assets):
        """Display asset records in the assets table."""
        self.ui.assets_tbl.setSortingEnabled(False)
        self.ui.assets_tbl.setRowCount(len(assets))
        self.ui.assets_tbl.clearContents()

        for row_index, asset in enumerate(assets):
            # Populate the text columns
            for column_index, value in enumerate(asset):
                cell = QTableWidgetItem(
                    "N/A" if value is None else str(value)
                )
                cell.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.ui.assets_tbl.setItem(row_index, column_index, cell)

    # -- entry point to asset desc --
    def select_asset(self):
        row = self.ui.assets_tbl.currentRow()
        # temporary fix when selecting an item after asset was selected
        if row < 0:
            return

        asset_id = self.ui.assets_tbl.item(row, 0).text()
        asset_desc = self.database.assets.get_asset(asset_id)
        self.populate_asset_desc(asset_desc)

        self.toggle_layout(self.ui.assets_desc_layout, True)

    # asset description
    def populate_asset_desc(self, asset_desc):
        """Display the selected asset's information."""
        self.ui.assets_desc_tbl.clearContents()

        for row_index, value in enumerate(asset_desc):
            cell = QTableWidgetItem(
                None if value is None else str(value)
            )
            self.ui.assets_desc_tbl.setItem(row_index, 0, cell)

        self.ui.assets_desc_tbl.setSortingEnabled(True)

    # external widgets
    def open_edit_item_window(self):
        """Open the item editing window."""
        self.edit_item_window = EditItemWindow(self.main_window, self.database)
        self.edit_item_window.exec()
        self.refresh_view()

        # remove this
        self.load_items_by_page(int(self.ui.current_page_lbl.text()))

    def open_edit_asset_window(self):
        """Open the asset editing window."""
        row         = self.ui.items_tbl.currentRow()
        item_id     = self.ui.items_tbl.item(row, 0).text()
        item_name   = self.ui.items_tbl.item(row, 1).text()
        item_model  = self.ui.items_tbl.item(row, 4).text()

        self.edit_asset_window = EditAssetWindow(item_id, item_name, item_model, self.main_window, self.database)
        self.edit_asset_window.exec()
        self.refresh_view()

        # remove this
        self.populate_assets_table()

    # refresh
    def refresh(self):
        """Refresh the visible tables and descriptions."""
        # Fix page navigation then do this
        pass
