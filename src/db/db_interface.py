import sqlite3 as sql3

# GENERIC
class DBInterface:
    def __init__(self, path):
        self.path = path
        
        self.connect()

        self.users = UsersRepository(self)
        self.items = ItemsRepository(self)
        self.assets = AssetsRepository(self)
        self.loans = LoansRepository(self)
        self.waitlist = WaitlistRepository(self)
        self.categories = CategoriesRepository(self)
        
    def connect(self):
        self.connection = sql3.connect(self.path)
        self.cursor = self.connection.cursor()
        return self.cursor

    def close(self):
        self.cursor.close()
        self.connection.close()

    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor

    def count_table(self, table):
        # improve as needed
        query = f"SELECT COUNT(*) FROM {table}"
        self.execute(query)
        return self.cursor.fetchone()

    def fetch_all(self, table, row=None, condition=None):
        query = f"SELECT * FROM {table}"
        self.execute(query)

        if row != None and condition != None:
            query = f"SELECT * FROM {table} WHERE {row} = ?"
            self.execute(query, (condition,))

        return self.cursor.fetchall()
        
    def fetch_one(self, table, row, condition):
        query = f"SELECT * FROM {table} WHERE {row} = ?"
        self.execute(query, (condition,))
        return self.cursor.fetchone()

    def insert_data(self, table, data):
        columns = ", ".join(data.keys())
        placeholders = ", ".join(["?"] * len(data))
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        self.execute(query, tuple(data.values()))

        return self.cursor.rowcount

    def update_data(self, table, row, condition, data):
        if not data:
            return

        set_clause = ", ".join(f"{column} = ?" for column in data)
        query = f"UPDATE {table} SET {set_clause} WHERE {row} = ?"
        params = tuple(data.values()) + (condition,)

        self.execute(query, params)

        return self.cursor.rowcount

    def delete_data(self, table, row, condition):
        query = f"DELETE FROM {table} WHERE {row} = ?"
        self.execute(query, (condition,))

        return self.cursor.rowcount

    def commit(self):
        self.connection.commit()
    
    def rollback(self):
        self.connection.rollback()


# SPECIALIZED
class UsersRepository:
    def __init__(self, database):
        self.database = database

    # --- COMMON --- 
    def get_users(self):
        return self.database.fetch_all("users")

    def get_user(self, user_id):
        # I think the ID number should do...
        return self.database.fetch_one("users", "user_id", user_id)

    def add_user(self, name, role, password, reference_no):
        # add error checks
        self.database.insert_data(
            table="users", 
            data={"name" : name, "role": role , "password": password , "reference_no" : reference_no}
        )
        self.database.connection.commit()

    def update_user(self, user_id, name, role, password, reference_no):
        self.database.update_data(
            table="users", 
            row="user_id", 
            condition=user_id,
            data={"name": name, "role": role, "password": password, "reference_no": reference_no},
        )
        self.database.commit()
    
    def delete_user(self, user_id):
        self.database.delete_data(
            table="users",
            row="user_id",
            condition=user_id
        )
        self.database.commit()

    # --- SPECIAL --- 
    def get_user_by_login(self, name, reference_no):
        query = f"""SELECT * FROM users WHERE name = ? AND reference_no = ?"""
        self.database.execute(query, (name,reference_no))
        return self.database.cursor.fetchone()

class ItemsRepository:
    def __init__(self, database):
        self.database = database

    # --- COMMON --- 
    def get_items(self):
        return self.database.fetch_all("items")

    def get_item(self, item_id):
        return self.database.fetch_one("items", "item_id", item_id)

    def add_item(self, name, category_id, manufacturer=None, model=None, img_location=None):
        self.database.insert_data(
            table="items", 
            data={"name" : name, 
                  "category_id": category_id , 
                  "manufacturer": manufacturer, 
                  "model" : model, 
                  "img_location": img_location}
        )
        self.database.commit()

    def update_item(self, item_id, name, category_id, manufacturer, model, img_location):
        self.database.update_data(
            table="items", 
            row = "item_id",
            condition=item_id,
            data={
                "name" : name, 
                "category_id": category_id , 
                "manufacturer": manufacturer, 
                "model" : model, 
                "img_location": img_location}
        )
        self.database.commit()

    def delete_item(self, item_id):
        self.database.delete_data(
            table="items",
            row="item_id",
            condition=item_id
        )
        self.database.commit()

    # --- SPECIAL --- 
    def get_clean_item():
        # NOTE: Implement soon
        pass

    def get_clean_items(self):
        query = """
            SELECT
                items.item_id,
                items.name,
                categories.category,
                items.manufacturer,
                items.model,
                items.img_location
            FROM items
            LEFT JOIN categories
                ON items.category_id = categories.category_id
        """
        return self.database.execute(query).fetchall()

    # Meh, I thought I needed this.
    def get_clean_item_per_batch(self, limit, page):
        offset = (page - 1) * limit
        query = f"""
            SELECT
                items.item_id,
                items.name,
                categories.category,
                items.manufacturer,
                items.model,
                items.img_location
            FROM items
            LEFT JOIN categories
                ON items.category_id = categories.category_id
            ORDER BY item_id
            LIMIT ? OFFSET ?
        """
        self.database.execute(query, (limit, offset))
        return self.database.cursor.fetchall()

class AssetsRepository:
    # NOTE:
    #   Asset conditions: {GOOD, DAMAGED, DEFECTIVE}
    def __init__(self, database):
        self.database = database

    # --- COMMON ---
    def get_assets(self):
        return self.database.fetch_all("assets")

    def get_asset(self, asset_id):
        return self.database.fetch_one("assets", "asset_id", asset_id)
        
    def add_asset(self, item_id, serial_no, condition, storage_location, date_acquired):
        self.database.insert_data(
            table="assets", 
            data={
                "item_id": item_id , 
                "serial_no": serial_no, 
                "condition" : condition, 
                "storage_location": storage_location,
                "date_acquired": date_acquired
                }
        )
        self.database.commit()

    def update_asset(self, asset_id, item_id, serial_no, condition, storage_location, date_acquired):
        self.database.update_data(
            table="assets",
            row="asset_id",
            condition=asset_id,
            data={
                "asset_id": asset_id,
                "item_id": item_id,
                "serial_no": serial_no,
                "condition": condition,
                "storage_location":storage_location,
                "date_acquired":date_acquired
            }
        )
        self.database.commit()

    def delete_asset(self, asset_id):
        self.database.delete_data(
            table="users",
            row="user_id",
            condition=asset_id
        )
        self.database.commit()

    # --- SPECIAL --- 
    def get_assets_by_item_id(self, item_id):
        return self.database.fetch_all("assets", "item_id", item_id)

class LoansRepository:
    def __init__(self, database):
        self.database = database

    # --- COMMON --- 
    def get_loans(self):
        return self.database.fetch_all("loans")

    def get_loan(self, loan_id):
        return self.database.fetch_one("loans", "loan_id", loan_id)

    def add_loan(self, asset_id, user_id, borrow_date, due_date, return_date, return_condition, status):
        self.database.insert_data(
            table="loans", 
            data={
                "asset_id": asset_id,
                "user_id": user_id,
                "borrow_date": borrow_date,
                "due_date": due_date,
                "return_date": return_date,
                "return_condition": return_condition,
                "status": status
            }
        )
        self.database.commit()

    def update_loan(self, loan_id, user_id, borrow_date, due_date, return_date, return_condition, status):
        self.database.update(
            table="loans",
            row="loan_id",
            condition=loan_id,
            data={
                "loan_id":loan_id,
                "user_id":user_id,
                "borrow_date":borrow_date,
                "due_date":due_date,
                "return_date":return_date,
                "return_condition":return_condition,
                "status":status
            }
        )
        self.database.commit()

    def delete_loan(self, loan_id):
        self.database.delete_data(
            table="loans",
            row="loan_id",
            condition=loan_id
        )
        self.database.commit()

    # --- SPECIAL ---
    def get_active_loans(self):
        return self.database.fetch_all("loans", "status", "BORROWED")

class WaitlistRepository:
    def __init__(self, database):
        self.database = database

    # --- COMMON --- 
    def get_waitlist(self):
        return self.database.fetch_all("waitlist")

    def get_waitlist_entry(self, waitlist_id):
        return self.database.fetch_one("waitlist", "waitlist_id", waitlist_id)

    def add_waitlist_entry(self, item_id, user_id, request_date, status):
        self.database.insert_data(
            table="waitlist", 
            data={
                "item_id": item_id,
                "user_id": user_id,
                "request_date": request_date,
                "status": status,
            }
        )
        self.database.commit()

    def update_waitlist_entry(self, waitlist_id, item_id, user_id, request_date, status):
        self.database.update_data(
            table="waitlist", 
            row="waitlist_id", 
            condition=waitlist_id,
            data={
                "item_id": item_id, 
                "user_id": user_id, 
                "request_date": request_date, 
                "status": status
                }
        )
        self.database.commit()

    def delete_waitlist_entry(self, waitlist_id):
        self.database.delete_data(
            table="users",
            row="user_id",
            condition=waitlist_id
        )
        self.database.commit()

    # --- SPECIAL ---

class CategoriesRepository:
    def __init__(self, database):
        self.database = database

    # --- COMMON ---
    def get_categories(self):
        return self.database.fetch_all("categories")

    def get_category(self, category_id):
        return self.database.fetch_one("categories", "category_id", category_id)

    def add_category(self, category_name):
        self.database.insert_data(
            table="categories",
            data={"category_name":category_name}
        )
        self.database.commit()

    def update_category(self, category_id, category_name):
        self.database.update_data(
            table="categories", 
            row="category_id", 
            condition=category_id,
            data={"category_name":category_name},
        )
        self.database.commit()

    def delete_category(self, category_id):
        self.database.update_data(
            table="categories", 
            row="category_id", 
            condition=category_id,
        )
        self.database.commit()

    # --- SPECIAL ---
    def get_category_id(self, category):
        return self.database.fetch_one("categories", "category", category)[0]