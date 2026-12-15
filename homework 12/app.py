import csv
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False  

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")
FIELDS = ["id", "first_name", "last_name", "age"]
EDITABLE = {"first_name", "last_name", "age"}


def read_students():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        students = []
        for row in csv.DictReader(f):
            row["id"] = int(row["id"])
            row["age"] = int(row["age"])
            students.append(row)
        return students


def write_students(students):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def next_id(students):
    return max((s["id"] for s in students), default=0) + 1


def error(message, code):
    return jsonify({"error": message}), code


def get_body():
    """Повертає (dict, None) або (None, відповідь з помилкою)."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return None, error("Тіло запиту порожнє або не є коректним JSON-об'єктом", 400)
    return data, None


def validate(data, required):
    """Перевіряє невідомі поля, відсутні поля та типи значень."""
    unknown = set(data) - EDITABLE
    if unknown:
        return error(f"Неіснуючі поля: {sorted(unknown)}", 400)
    missing = set(required) - set(data)
    if missing:
        return error(f"Відсутні обов'язкові поля: {sorted(missing)}", 400)
    for key in ("first_name", "last_name"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            return error(f"Поле '{key}' має бути непорожнім рядком", 400)
    if "age" in data:
        age = data["age"]
        if isinstance(age, bool) or not isinstance(age, int) or age < 0:
            return error("Поле 'age' має бути невід'ємним цілим числом", 400)
    return None


@app.get("/students")
def get_students():
    students = read_students()
    last_name = request.args.get("last_name")
    if last_name is not None:
        found = [s for s in students if s["last_name"].lower() == last_name.lower()]
        if not found:
            return error(f"Студентів з прізвищем '{last_name}' не знайдено", 404)
        return jsonify(found), 200
    return jsonify(students), 200


@app.get("/students/<int:student_id>")
def get_student(student_id):
    for s in read_students():
        if s["id"] == student_id:
            return jsonify(s), 200
    return error(f"Студента з ID {student_id} не знайдено", 404)


@app.get("/students/last_name/<last_name>")
def get_by_last_name(last_name):
    found = [s for s in read_students() if s["last_name"].lower() == last_name.lower()]
    if not found:
        return error(f"Студентів з прізвищем '{last_name}' не знайдено", 404)
    return jsonify(found), 200


@app.post("/students")
def create_student():
    data, err = get_body()
    if err:
        return err
    err = validate(data, required=EDITABLE)
    if err:
        return err
    students = read_students()
    student = {
        "id": next_id(students),
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": data["age"],
    }
    students.append(student)
    write_students(students)
    return jsonify(student), 201


@app.put("/students/<int:student_id>")
def update_student(student_id):
    students = read_students()
    student = next((s for s in students if s["id"] == student_id), None)
    if student is None:
        return error(f"Студента з ID {student_id} не знайдено", 404)
    data, err = get_body()
    if err:
        return err
    err = validate(data, required=EDITABLE)
    if err:
        return err
    student["first_name"] = data["first_name"].strip()
    student["last_name"] = data["last_name"].strip()
    student["age"] = data["age"]
    write_students(students)
    return jsonify(student), 200


@app.patch("/students/<int:student_id>")
def patch_student(student_id):
    students = read_students()
    student = next((s for s in students if s["id"] == student_id), None)
    if student is None:
        return error(f"Студента з ID {student_id} не знайдено", 404)
    data, err = get_body()
    if err:
        return err
    unknown = set(data) - {"age"}
    if unknown:
        return error(f"Неіснуючі або недозволені поля для PATCH: {sorted(unknown)}", 400)
    err = validate(data, required={"age"})
    if err:
        return err
    student["age"] = data["age"]
    write_students(students)
    return jsonify(student), 200


@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    students = read_students()
    remaining = [s for s in students if s["id"] != student_id]
    if len(remaining) == len(students):
        return error(f"Студента з ID {student_id} не знайдено", 404)
    write_students(remaining)
    return jsonify({"message": f"Студента з ID {student_id} успішно видалено"}), 200


if __name__ == "__main__":
    app.run(debug=True)