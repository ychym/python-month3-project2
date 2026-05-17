
students_table = """
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone_number INTEGER NOT NULL
    ) 
"""
#CRUD

create_student = 'INSERT INTO students VALUES (?)'

select_student = 'SELECT * FROM students'

update_student = 'UPDATE students SET name = ? WHERE id = ?'

delete_student = 'DELETE FROM students WHERE id = ?'