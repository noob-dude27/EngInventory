from src.dsa.dsa_manager import dsa_manager
from src.ui.ui_manager import ui_manager
from src.db.db_manager import db_manager
from src.services.auth_manager import auth_manager

default_path = "src/db/inventory.db"

# TODO: Use status codes soon

class app_manager:
    def __init__(self, db_path=default_path):
        self.db = db_manager(db_path)
        self.dsa = dsa_manager()
        self.ui = ui_manager(self)
        self.auth = auth_manager()
        self.img_handler = None

    # Use status codes
    def login(self, data):
        # Polish later
        name = data[0]
        password = data[1]
        reference_no = data[2]

        matching = self.db.users.get_user_by_login(name, reference_no)
       
        if matching is None:
            return False

        matching_role = matching[2]
        matching_password = matching[3]
        
        if not self.auth.verify_password(password, matching_password):
            return False

        if matching_role == "ADMIN":
            self.ui.open_admin_window()
        else:
            self.ui.open_user_window()

        return True

    # Use status codes
    def register(self, data):
        # Polish later
        name = data[0]
        password = data[1]
        reference_number = data[2]
        role = "USER"

        self.auth.hash_password(password)

        self.db.users.add_user(name, role, password, reference_number)

        return True

    # call directly to the admin?
    # NOTE: probably needs data structures?
    # ---------------------------------------------------------------------- 
    def get_items(self):
        items = self.db.items.get_clean_items()
        return items

    def get_assets(self, item_id):
        assets = self.db.assets.get_assets_by_item_id(item_id)
        return assets

    def get_asset(self, item_id):
        return self.db.assets.get_asset(item_id)

    def get_categories(self):
        return self.db.categories.get_categories()

    def insert_new_item(self, data):
        category_id = self.db.categories.get_category_id(data[1])
        self.db.items.add_item(data[0], category_id, data[2], data[3], data[4])

    def insert_new_asset(self, data):
        self.db.assets.add_asset(data[0], data[1], data[2], data[3], data[4])
    # ---------------------------------------------------------------------- 

if __name__ == "__main__":
    pass