from database import (
    create_database,
    view_students,
    add_student,
    delete_student,
    update_student_details,
    get_student_by_id
)
from flask import Flask, render_template, request, redirect, url_for
from database import create_database, view_students
from analytics import (
    calculate_analytics,
    generate_performance_chart,
    calculate_department_analytics
)
from analytics import generate_performance_chart

app = Flask(__name__)

# Initialize database
create_database()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/students")
def students():
    records = view_students()
    return render_template("students.html", students=records)

@app.route("/add_student", methods=["GET", "POST"])
def add_student_route():

    if request.method == "POST":

        name = request.form["name"].strip()
        department = request.form["department"].strip()

        try:
            age = int(request.form["age"])
            marks = float(request.form["marks"])

        except ValueError:
            return "Error: Age and marks must be valid numbers!"

        if not name or not department:
            return "Error: Name and department cannot be empty!"

        if age <= 0:
            return "Error: Age must be greater than zero!"

        if marks < 0 or marks > 100:
            return "Error: Marks must be between 0 and 100!"

        add_student(name, age, department, marks)

        return redirect("/students")

    return render_template("add_student.html")
@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student_page(student_id):

    delete_student(student_id)

    return redirect(url_for("students"))

@app.route("/edit_student/<int:student_id>", methods=["GET", "POST"])
def edit_student_page(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        return "Student not found", 404

    if request.method == "POST":

        name = request.form["name"]
        age = int(request.form["age"])
        department = request.form["department"]
        marks = float(request.form["marks"])

        update_student_details(
            student_id, name, age, department, marks
        )

        return redirect(url_for("students"))

    return render_template("edit_student.html", student=student)


@app.route("/dashboard")
def dashboard():

    analytics = calculate_analytics()

    generate_performance_chart()

    department_data = calculate_department_analytics()

    return render_template(
        "dashboard.html",
        analytics=analytics,
        department_data=department_data
    )

if __name__ == "__main__":
    app.run(debug=True)