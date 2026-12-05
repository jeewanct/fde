
# Data types in sql 
# INTEGER, REAL AND TEXT 
import sqlite3



connection = sqlite3.connect(':memory:')
cursor = connection.cursor()

# creating table - Its always best habit to check table existance first 
table_details = """
CREATE TABLE Student
(name TEXT, age INTEGER)
"""
table_details_with_check = """
CREATE TABLE IF NOT EXISTST Student 
(name TEXT, age INTEGER)
"""

cursor.execute(table_details)


# Inserting single value 
student1 = """
INSERT INTO Student VALUES 
('Jeevan', 10)
"""
cursor.execute(student1)

# Inserting multiple value in table 
students = """
INSERT INTO Student VALUES 
('first student', 20),
('second student', 30),
('third student, 50')
"""

# Inserting values from variables 
student_name = "Bharat"
student_age = 30

variable_insertion = """
INSERT INTO Student VALUES
(?, ?)
"""
cursor.execute(variable_insertion, (student_name, student_age))

# inserting multiple values using executemany method
student_list = [
    ('first student', 40),
    ('second student', 30),
    ('third student', 50)
]
inserting_list_of_student = """
INSERT INTO Student VALUES
(?, ?)
"""

cursor.executemany(inserting_list_of_student, student_list)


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

# Getting the values 

student_details = """
SELECT * FROM UniqueStudent
"""
cursor.execute(student_details)

# Select query in details 
# SELECT * FROM UniqueStudent 
# * represents all coloumns 
# If you want particular coloumns provide coloumn name
name_age_query = """
SELECT name, age FROM UniqueStudent
"""
cursor.execute(name_age_query)

# rember use fetch command once 
#results = cursor.fetchall()
# for result in results:
#     print(result[0], result[1])

# Get first row 
#first_row = cursor.fetchone() 
#print(first_row)

# count the number of rows 
count_rows = """
SELECT COUNT(*) FROM UniqueStudent
"""
cursor.execute(count_rows)
count = cursor.fetchone()[0]
print(count)

# Where clause
age_30 = """
SELECT * FROM UniqueStudent WHERE age = 30
""" 
cursor.execute(age_30)
print(cursor.fetchall())

name_XYZ = """
SELECT * FROM UniqueStudent WHERE name = 'XYZ'
""" 
cursor.execute(name_XYZ)
print(cursor.fetchall())

# finding rows via variable 
xyz_name = "XYZ"
name_variable_XYZ = """
SELECT * FROM UniqueStudent WHERE name = ?
""" 
cursor.execute(name_variable_XYZ, (xyz_name, ))
print(cursor.fetchall())

# AND OR condition
and_condition = """
SELECT * FROM UniqueStudent WHERE age = 30 AND name = 'XYZ'
"""
cursor.execute(and_condition)
print("And or condition", cursor.fetchall())

# like 
like_condition = """
SELECT * FROM UniqueStudent WHERE name like '%Y%'
"""
cursor.execute(like_condition)
print("like condition", cursor.fetchall())

# order by sort lowest to highest 
# to sort Descending use DESC
order_by_query = """
SELECT * FROM UniqueStudent order by age
"""
cursor.execute(order_by_query)
print("order by query result", cursor.fetchall())

# limit resuts 
limit_results = """
SELECT * from UniqueStudent WHERE age > 5 ORDER BY age LIMIT 1
"""
cursor.execute(limit_results)
print(cursor.fetchall())

# update query 
update_query = """
UPDATE UniqueStudent SET age = 15 where name = 'Gyanesh'
"""
cursor.execute(update_query)

result_after_update = """
SELECT * from UniqueStudent
"""
cursor.execute(result_after_update)
print("Update query", cursor.fetchall())


# delete from table 
delete_record = """
DELETE FROM UniqueStudent WHERE name = 'XYZ'
"""
cursor.execute(delete_record)

cursor.execute(result_after_update)
print("delete query", cursor.fetchall())