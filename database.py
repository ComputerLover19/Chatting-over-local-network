import sqlite3 as sq

class Database:
    table = """
CREATE TABLE IF NOT EXISTS store(
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    location TEXT NOT NULL,
    things TEXT NOT NULL,
    price FLOAT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('Pending', 'Completed')) DEFAULT 'Pending'
)
"""
    def __init__(self):
        self.connection = sq.connect("databse.db")
        self.cursor = self.connection.cursor()
        self.cursor.execute(self.table)
        self.connection.commit()



