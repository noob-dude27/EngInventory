from src.db.db_manager import database_interface
import unittest

class test_normal_cases(unittest.TestCase):
    # NOTE: Entries resemble something like: (rowid, name, role, id_number)

    def setUp(self):
        self.database = database_interface("tests/unit/db/test_schema.db")

    def tearDown(self):
        self.database.rollback()
        self.database.close()

    def test_execute(self):
        query = "SELECT name FROM users WHERE rowid = ?"
        rowid = '1'
        self.database.execute(query, rowid)
        self.assertEqual('John', self.database.cursor.fetchone()[0])

    def test_fetch_all(self):
        result = self.database.fetch_all("users")
        self.assertEqual(len(result), 2)

    def test_fetch_one(self):
        result = self.database.fetch_one(
            table="users",
            row="name",
            condition="John")
        self.assertEqual((1,"John", "STUDENT", "26-1-0003"), result)

    def test_insert_data(self):
        self.database.insert_data(
            table="users",
            data={"name":"George", "role":"ADMIN", "reference_no":"26-1-0005"}
        )

        self.database.execute("SELECT COUNT(*) FROM users")
        count = self.database.cursor.fetchone()
        self.assertEqual(3, count[0])

    def test_update_data(self):
        new_name = "Chisisi"
        affected = self.database.update_data(
            table="users",
            row="user_id",
            condition=1,
            data={"name": new_name, "role":"STUDENT", "reference_no":"26-1-0003"}
        )
        result = self.database.fetch_one("users", "user_id", 1)
        self.assertEqual(1, affected)
        self.assertEqual(new_name, result[1])

    def test_delete_data(self):
        affected = self.database.delete_data(
            table="users",
            row="user_id",
            condition=1,
        )
        self.assertEqual(1, affected)

if __name__ == "__main__":
    unittest.main()