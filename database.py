import sqlite3

def connect_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        course TEXT,
        phone TEXT
    )
    """)

    conn.commit()
    return conn


def add_student(name, course, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name, course, phone) VALUES (?, ?, ?)",
        (name, course, phone)
    )

    conn.commit()
    conn.close()


def get_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    conn.close()
    return data


def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


def update_student(student_id, name, course, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name=?, course=?, phone=?
        WHERE id=?
        """,
        (name, course, phone, student_id)
    )

    conn.commit()
    conn.close()


def search_student(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM students
        WHERE name LIKE ?
        OR course LIKE ?
        OR phone LIKE ?
        """,
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
    )

    data = cursor.fetchall()

    conn.close()
    return data