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

        # Initialize UI
        self.setup_ui()

        # Load database records and DSA structures
        self.reload_data()

        # Connect UI signals
        self.connect_signals()

        # Display initial results
        self.load_items()
        self.item_id = 0 # displays nothing (hack)
        self.paginate_items(1)
        
    # --- UNIVERSAL METHODS ---
    def setup_ui(self):
        """Configure the inventory management UI."""
        self.ui.assets_layout.setCollapsible(0, False)
        self.ui.assets_layout.setCollapsible(1, True)

        self.load_categories()

    def load_categories(self):
        """Load categories into the combobox."""
        self.ui.categories_combobox.clear()

        self.ui.categories_combobox.addItem("All Categories")

        for category in self.database.categories.get_categories():
            self.ui.categories_combobox.addItem(category[1])

    def connect_signals(self):
        """Connect UI signals to their corresponding methods."""
        # items
        self.ui.right_page_btn.clicked.connect(lambda: self.navigate_items(1))
        self.ui.left_page_btn.clicked.connect(lambda: self.navigate_items(-1))
        self.ui.new_item_btn.clicked.connect(self.open_edit_item_window)
        self.ui.item_search_bar.textChanged.connect(self.load_items)
        self.ui.items_tbl.itemSelectionChanged.connect(self.select_item)
        self.ui.categories_combobox.currentTextChanged.connect(self.load_items)
        self.ui.sort_by_combobox.currentTextChanged.connect(self.load_items)

        # assets
        self.ui.assets_tbl.itemSelectionChanged.connect(self.select_asset)
        self.ui.add_assets_btn.clicked.connect(self.open_edit_asset_window)
        self.ui.assets_search_bar.textChanged.connect(
            lambda: self.load_assets(self.item_id)
        )

    def reload_data(self):
        """Reload database records and rebuild DSA structures."""
        self.load_dsa_with_items()
        self.load_dsa_with_assets(self.item_id)

    def load_dsa_with_items(self):
        """Load item records into the DSA structures."""
        self.items_trie = Trie()
        self.items_hash_table = HashTable()
        self.items_avl_tree = AVLTree()

        self.all_items = self.database.items.get_clean_items()
        self.item_results = []

        for item in self.all_items:
            self.items_hash_table.insert(str(item[0]), item)
            self.items_trie.insert(item[1], item[0])

    def load_dsa_with_assets(self, item_id):
        """Load asset records into the DSA structures."""
        self.assets_hash_table_by_id = HashTable()
        self.assets_hash_table_by_serial_no = HashTable()
        self.all_assets = self.database.assets.get_assets_by_item_id(item_id)

        for asset in self.all_assets:
            self.assets_hash_table_by_id.insert(str(asset[0]), asset)
            self.assets_hash_table_by_serial_no.insert(asset[2], asset)

    def toggle_layout(self, layout, enabled):
        for i in range(layout.count()):
            item = layout.itemAt(i)

            if item.widget():
                item.widget().setEnabled(enabled)

            elif item.layout():
                self.toggle_layout(item.layout(), enabled)

    # --- ITEMS TABLE ---
    # loading and filtering
    def load_items(self):
        search_text = self.ui.item_search_bar.text()
        category = self.ui.categories_combobox.currentText()
        sort_by = self.ui.sort_by_combobox.currentText()

        # Get starting result set
        if search_text:
            self.item_results = self.search_items()
        else:
            self.item_results = self.all_items

        # Apply category filter
        if category != "All Categories":
            self.item_results = self.filter_items_by_category(self.item_results, category)

        # Apply sorting
        self.item_results = self.sort_items(self.item_results, sort_by)
        self.paginate_items(1)

    def search_items(self):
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

    def filter_items_by_category(self, items, category):
        if category == "All Categories":
            return items

        return [
            item for item in items
            if item[2] == category
        ]

    # display and formatting
    def paginate_items(self, page):
        total_items = len(self.item_results)
        total_pages = max(1, math.ceil(total_items / self.ITEMS_PER_PAGE))

        # Keep page within valid bounds
        page = max(1, min(page, total_pages))
        self.ui.current_page_lbl.setText(str(page))

        # Get records for the selected page
        start = (page - 1) * self.ITEMS_PER_PAGE
        end = start + self.ITEMS_PER_PAGE
        page_items = self.item_results[start:end]

        # Update pagination display
        self.ui.total_page_lbl.setText(str(total_pages))

        # Populate the table
        self.populate_items_table(page_items)

    def navigate_items(self, increment):
        current_page = int(self.ui.current_page_lbl.text())
        new_page = current_page + increment
        
        if 1 <= new_page <= int(self.ui.total_page_lbl.text()):
            self.paginate_items(int(self.ui.current_page_lbl.text()) + increment)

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

    # entry point to assets ->
    def select_item(self):
        row = self.ui.items_tbl.currentRow()
        self.item_id = self.ui.items_tbl.item(row, 0).text()

        self.load_assets(self.item_id)
        self.toggle_layout(self.ui.assets_list_layout, True)

    # --- ASSETS TABLE ---
    def load_assets(self, item_id):
        self.load_dsa_with_assets(item_id)
        search_text = self.ui.assets_search_bar.text()
        # Get starting result set
        if search_text:
            results = self.search_assets()
        else:
            results = self.all_assets

        # Keep only assets belonging to the selected inventory item
        for asset in results:
            if asset[1] == item_id:
                results.append(asset)

        # Prepare basic information for display
        self.assets_basic_info = []

        for asset in results:
            info = (asset[0], asset[2], asset[3], asset[6])
            self.assets_basic_info.append(info)

        self.populate_assets_table(self.assets_basic_info)

    def search_assets(self):
        """Search assets by serial number or asset ID."""
        search_type = self.ui.assets_search_type_combobox.currentText()
        search_text = self.ui.assets_search_bar.text()

        assets = []

        if search_type == "Serial No":
            asset = self.assets_hash_table_by_serial_no.retrieve(search_text)

            if asset is not None:
                assets.append(asset)

        elif search_type == "Asset ID":
            asset = self.assets_hash_table_by_id.retrieve(search_text)

            if asset is not None:
                assets.append(asset)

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

    # entry point to asset desc ->
    def select_asset(self):
        row = self.ui.assets_tbl.currentRow()
        # temporary fix when selecting an item after asset was selected
        if row < 0:
            return

        asset_id = self.ui.assets_tbl.item(row, 0).text()
        asset_desc = self.database.assets.get_asset(asset_id)
        self.populate_asset_desc(asset_desc)

        self.toggle_layout(self.ui.assets_desc_layout, True)

    # --- ASSET DESCRIPTION ---
    def populate_asset_desc(self, asset_desc):
        """Display the selected asset's information."""
        self.ui.assets_desc_tbl.clearContents()

        for row_index, value in enumerate(asset_desc):
            cell = QTableWidgetItem(
                None if value is None else str(value)
            )
            self.ui.assets_desc_tbl.setItem(row_index, 0, cell)

        self.ui.assets_desc_tbl.setSortingEnabled(True)

    # refresh everything
    def refresh(self):
        """Refresh the visible tables and descriptions."""
        # Fix page navigation then do this
        pass

    # --- EXTERNAL WIDGETS --- 
    def open_edit_item_window(self):
        """Open the item editing window."""
        self.edit_item_window = EditItemWindow(self.main_window, self.database)
        self.edit_item_window.exec()
        self.reload_data()
        self.load_items()
        self.paginate_items(1)

    def open_edit_asset_window(self):
        """Open the asset editing window."""
        row         = self.ui.items_tbl.currentRow()
        item_id     = self.ui.items_tbl.item(row, 0).text()
        item_name   = self.ui.items_tbl.item(row, 1).text()
        item_model  = self.ui.items_tbl.item(row, 4).text()

        self.edit_asset_window = EditAssetWindow(item_id, item_name, item_model, self.main_window, self.database)
        self.edit_asset_window.exec()
        self.reload_data()
        self.load_assets(self.item_id)