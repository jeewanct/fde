# Download 
# https://sqlitebrowser.org/ 
import sqlite3
from pathlib import Path

db_path = Path.home() / "Desktop" / "my_data.db"

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Table with primary key 
# In every table the rows values can be duplicate
# so its always best practise to provide primary key to an coloumn to make it unique
table_with_primary_key = """
CREATE TABLE IF NOT EXISTS UniqueStudent
(id INTEGER PRIMARY KEY, name TEXT, age INTEGER)
"""

cursor.execute(table_with_primary_key)

unique_students = [
    ("XYZ", 43),
    ("XYZ", 30),
    ("Ramesh", 50),
    ("Gyanesh", 5)
]
unique_students_insert = """
INSERT INTO UniqueStudent (name, age) VALUES
(?, ?)
"""
cursor.executemany(unique_students_insert, unique_students)

connection.commit() 




