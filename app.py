
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

DATABASE = "students.db"


# Connect to the database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create the students table automatically
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            reg_no TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Student registration
@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name", "").strip()
    reg_no = request.form.get("reg_no", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()

    if not all([name, reg_no, email, course]):
        return render_template(
            "result.html",
            success=False,
            message="All fields are required."
        )

    conn = get_db_connection()

    try:
        conn.execute(
            """
            INSERT INTO students (name, reg_no, email, course)
            VALUES (?, ?, ?, ?)
            """,
            (name, reg_no, email, course)
        )

        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()

        return render_template(
            "result.html",
            success=False,
            message="Registration number already exists."
        )

    conn.close()

    student = {
        "name": name,
        "reg_no": reg_no,
        "email": email,
        "course": course
    }

    return render_template(
        "result.html",
        success=True,
        student=student
    )


# Display registered students
@app.route("/students")
def registered_students():

    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "students.html",
        students=students
    )


# About page
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
