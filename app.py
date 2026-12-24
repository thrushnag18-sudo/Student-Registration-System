from flask import Flask, jsonify,request,render_template
from db import get_connection

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def get_students():
    conn = get_connection()

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM dbo.Students")

        columns = [column[0] for column in cursor.description]

        students = []

        for row in cursor.fetchall():
            students.append(dict(zip(columns, row)))

        return jsonify(students)

    finally:
        conn.close()

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO dbo.Students
            (StudentNumber, FirstName, LastName,
             Email, Phone, Course, DateOfBirth,
             Gender, Address)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["StudentNumber"],
            data["FirstName"],
            data["LastName"],
            data["Email"],
            data.get("Phone"),
            data.get("Course"),
            data.get("DateOfBirth"),
            data.get("Gender"),
            data.get("Address")
        ))

        conn.commit()

        return jsonify({
            "message": "Student registered successfully"
        }), 201

    finally:
        conn.close()

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE dbo.Students
            SET StudentNumber = ?,
                FirstName = ?,
                LastName = ?,
                Email = ?,
                Phone = ?,
                Course = ?,
                DateOfBirth = ?,
                Gender = ?,
                Address = ?
            WHERE StudentID = ?
        """, (
            data["StudentNumber"],
            data["FirstName"],
            data["LastName"],
            data["Email"],
            data.get("Phone"),
            data.get("Course"),
            data.get("DateOfBirth"),
            data.get("Gender"),
            data.get("Address"),
            student_id
        ))

        if cursor.rowcount == 0:
            return jsonify({"message": "Student not found"}), 404

        conn.commit()

        return jsonify({
            "message": "Student updated successfully"
        }), 200

    finally:
        conn.close()
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM dbo.Students WHERE StudentID = ?",
            (student_id,)
        )

        if cursor.rowcount == 0:
            return jsonify({"message": "Student not found"}), 404

        conn.commit()

        return jsonify({
            "message": "Student deleted successfully"
        }), 200

    finally:
        conn.close()      
if __name__ == "__main__":
    app.run(debug=True)