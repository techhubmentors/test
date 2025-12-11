from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from project.models import Student
from project import db
from project.forms import StudentForm

main = Blueprint("main", __name__)

# UI routes
@main.route("/")
def index():
    students = Student.query.order_by(Student.id).all()
    return render_template("students.html", students=students)

@main.route("/add", methods=["GET", "POST"])
def add_student():
    form = StudentForm()
    if form.validate_on_submit():
        student = Student(name=form.name.data, email=form.email.data, age=form.age.data)
        db.session.add(student)
        db.session.commit()
        return redirect(url_for("main.index"))
    return render_template("add_student.html", form=form)

@main.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = Student.query.get_or_404(id)
    form = StudentForm(obj=student)
    if form.validate_on_submit():
        student.name = form.name.data
        student.email = form.email.data
        student.age = form.age.data
        db.session.commit()
        return redirect(url_for("main.index"))
    return render_template("edit_student.html", form=form)

@main.route("/delete/<int:id>", methods=["GET"])
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("main.index"))

# API routes (JSON)
@main.route("/api/students", methods=["GET"])
def api_get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])

@main.route("/api/students/<int:id>", methods=["GET"])
def api_get_student(id):
    s = Student.query.get_or_404(id)
    return jsonify(s.to_dict())

@main.route("/api/students", methods=["POST"])
def api_create_student():
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    age = data.get("age")
    if not (name and email and age):
        return jsonify({"error":"name,email,age required"}), 400
    student = Student(name=name, email=email, age=age)
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201

@main.route("/api/students/<int:id>", methods=["PUT"])
def api_update_student(id):
    s = Student.query.get_or_404(id)
    data = request.get_json() or {}
    s.name = data.get("name", s.name)
    s.email = data.get("email", s.email)
    s.age = data.get("age", s.age)
    db.session.commit()
    return jsonify(s.to_dict())

@main.route("/api/students/<int:id>", methods=["DELETE"])
def api_delete_student(id):
    s = Student.query.get_or_404(id)
    db.session.delete(s)
    db.session.commit()
    return jsonify({"message":"deleted"})