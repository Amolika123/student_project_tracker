from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="student_project_tracker"
    )

# Home — list all students
@app.route("/")
def index():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    db.close()
    return render_template("index.html", students=students)

# Student profile — show student + their projects
@app.route("/student/<int:id>")
def profile(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE id = %s", (id,))
    student = cursor.fetchone()
    cursor.execute("SELECT * FROM projects WHERE student_id = %s", (id,))
    projects = cursor.fetchall()
    db.close()
    return render_template("profile.html", student=student, projects=projects)

# Add student — show form
@app.route("/add-student", methods=["GET"])
def add_student_form():
    return render_template("add_student.html")

# Add student — handle form submit
@app.route("/add-student", methods=["POST"])
def add_student():
    name = request.form["name"]
    email = request.form["email"]
    department = request.form["department"]
    year = request.form["year"]
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO students (name, email, department, year) VALUES (%s, %s, %s, %s)",
        (name, email, department, year)
    )
    db.commit()
    new_id = cursor.lastrowid
    db.close()
    return redirect(url_for("profile", id=new_id))

# Add project — show form
@app.route("/add-project/<int:student_id>", methods=["GET"])
def add_project_form(student_id):
    return render_template("add_project.html", student_id=student_id)

# Add project — handle form submit
@app.route("/add-project", methods=["POST"])
def add_project():
    student_id = request.form["student_id"]
    title = request.form["title"]
    description = request.form["description"]
    tech_used = request.form["tech_used"]
    status = request.form["status"]
    start_date = request.form["start_date"]
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO projects (student_id, title, description, tech_used, status, start_date) VALUES (%s, %s, %s, %s, %s, %s)",
        (student_id, title, description, tech_used, status, start_date)
    )
    db.commit()
    db.close()
    return redirect(url_for("profile", id=student_id))

# Delete project
@app.route("/delete-project/<int:id>/<int:student_id>", methods=["POST"])
def delete_project(id, student_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM projects WHERE id = %s", (id,))
    db.commit()
    db.close()
    return redirect(url_for("profile", id=student_id))
@app.route("/delete-student/<int:id>", methods=["POST"])
def delete_student(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM students WHERE id = %s", (id,))
    db.commit()
    db.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)