import sqlite3

db_path = r"student_info.db"
connection = sqlite3.connect(db_path)

cursor = connection.cursor()

SQL = """
CREATE TABLE student_info(
id integer,
name text,
address text
);
"""
# cursor.execute(SQL)

INSERT_SQL = """
INSERT INTO student_info(id, name, address)
VALUES (1, 'Roshan', 'Butwal')
"""
# cursor.execute(INSERT_SQL)
# connection.commit()

data_to_insert = [
    [2, "Ram", "KTM"], 
    [3, "Raj", "PKR"]
    ]

INSERT_SQL = "INSERT INTO student_info(id, name, address) VALUES (?, ?, ?)"
cursor.executemany(INSERT_SQL, data_to_insert)
connection.commit()

user_name='Raj'
SELECT_SQL = f"SELECT * FROM student_info WHERE name='{user_name}'"
cursor.execute(SELECT_SQL)
result = cursor.fetchall()
print(result)