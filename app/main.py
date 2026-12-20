"""Menu-driven Student Management System using Python and MySQL."""

import os
import sys
from decimal import Decimal, InvalidOperation

import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Create a MySQL connection using settings from the .env file."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "student_management"),
    )


def read_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def show_departments(cursor):
    cursor.execute("SELECT dept_id, dept_name FROM Departments ORDER BY dept_name")
    rows = cursor.fetchall()
    print("\nDepartments:")
    for row in rows:
        print(f"  {row['dept_id']}: {row['dept_name']}")
    return rows


def add_student(connection):
    cursor = connection.cursor()
    try:
        print("\n--- Add Student ---")
        enrollment_no = read_required("Enrollment number: ")
        full_name = read_required("Full name: ")
        email = input("Email (optional): ").strip() or None
        phone = input("Phone (optional): ").strip() or None
        departments = show_departments(cursor)
        if not departments:
            print("No departments found. Add departments in MySQL first.")
            return
        dept_id = int(read_required("Department ID: "))
        admission_year = input("Admission year (e.g. 2026, optional): ").strip() or None

        cursor.execute(
            """INSERT INTO Students
               (enrollment_no, full_name, email, phone, dept_id, admission_year)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (enrollment_no, full_name, email, phone, dept_id, admission_year),
        )
        connection.commit()
        print("Student added successfully.")
    except (ValueError, Error) as exc:
        connection.rollback()
        print(f"Could not add student: {exc}")
    finally:
        cursor.close()


def list_students(connection):
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            """SELECT s.student_id, s.enrollment_no, s.full_name, s.email,
                      d.dept_name
               FROM Students s
               JOIN Departments d ON s.dept_id = d.dept_id
               ORDER BY s.student_id"""
        )
        rows = cursor.fetchall()
        print("\n--- Student List ---")
        if not rows:
            print("No students found.")
        for row in rows:
            print(
                f"{row['student_id']} | {row['enrollment_no']} | "
                f"{row['full_name']} | {row['dept_name']} | {row['email'] or '-'}"
            )
    except Error as exc:
        print(f"Database error: {exc}")
    finally:
        cursor.close()


def search_student(connection):
    cursor = connection.cursor(dictionary=True)
    try:
        enrollment_no = read_required("Enter enrollment number: ")
        cursor.execute(
            """SELECT s.*, d.dept_name FROM Students s
               JOIN Departments d ON s.dept_id = d.dept_id
               WHERE s.enrollment_no = %s""",
            (enrollment_no,),
        )
        row = cursor.fetchone()
        if row:
            for key, value in row.items():
                print(f"{key}: {value}")
        else:
            print("Student not found.")
    except Error as exc:
        print(f"Database error: {exc}")
    finally:
        cursor.close()


def update_student(connection):
    cursor = connection.cursor()
    try:
        enrollment_no = read_required("Enrollment number of student to update: ")
        new_email = input("New email (leave blank to keep current): ").strip()
        new_phone = input("New phone (leave blank to keep current): ").strip()
        new_name = input("New full name (leave blank to keep current): ").strip()

        updates = []
        values = []
        if new_email:
            updates.append("email = %s")
            values.append(new_email)
        if new_phone:
            updates.append("phone = %s")
            values.append(new_phone)
        if new_name:
            updates.append("full_name = %s")
            values.append(new_name)

        if not updates:
            print("Nothing to update.")
            return

        values.append(enrollment_no)
        cursor.execute(
            f"UPDATE Students SET {', '.join(updates)} WHERE enrollment_no = %s",
            tuple(values),
        )
        connection.commit()
        print("Student updated." if cursor.rowcount else "No matching student found.")
    except Error as exc:
        connection.rollback()
        print(f"Could not update student: {exc}")
    finally:
        cursor.close()


def delete_student(connection):
    cursor = connection.cursor()
    try:
        enrollment_no = read_required("Enrollment number of student to delete: ")
        confirm = input(
            "This also deletes that student's enrollments and marks. Type DELETE to confirm: "
        ).strip()
        if confirm != "DELETE":
            print("Deletion cancelled.")
            return
        cursor.execute("DELETE FROM Students WHERE enrollment_no = %s", (enrollment_no,))
        connection.commit()
        print("Student deleted." if cursor.rowcount else "No matching student found.")
    except Error as exc:
        connection.rollback()
        print(f"Could not delete student: {exc}")
    finally:
        cursor.close()


def enroll_student(connection):
    cursor = connection.cursor(dictionary=True)
    try:
        print("\n--- Enroll Student in Course ---")
        cursor.execute("SELECT student_id, enrollment_no, full_name FROM Students ORDER BY full_name")
        students = cursor.fetchall()
        for s in students:
            print(f"{s['student_id']}: {s['enrollment_no']} - {s['full_name']}")
        student_id = int(read_required("Student ID: "))

        cursor.execute("SELECT course_id, course_code, course_name FROM Courses ORDER BY course_code")
        courses = cursor.fetchall()
        for c in courses:
            print(f"{c['course_id']}: {c['course_code']} - {c['course_name']}")
        course_id = int(read_required("Course ID: "))
        semester = int(read_required("Semester (1-8): "))
        academic_year = read_required("Academic year (e.g. 2026-2027): ")

        cursor.execute(
            """INSERT INTO Enrollments
               (student_id, course_id, semester, academic_year, enrolled_on)
               VALUES (%s, %s, %s, %s, CURDATE())""",
            (student_id, course_id, semester, academic_year),
        )
        connection.commit()
        print("Enrollment created.")
    except (ValueError, Error) as exc:
        connection.rollback()
        print(f"Could not create enrollment: {exc}")
    finally:
        cursor.close()


def record_marks(connection):
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            """SELECT e.enrollment_id, s.enrollment_no, c.course_code, c.course_name,
                      e.semester, e.academic_year
               FROM Enrollments e
               JOIN Students s ON e.student_id = s.student_id
               JOIN Courses c ON e.course_id = c.course_id
               ORDER BY e.enrollment_id"""
        )
        rows = cursor.fetchall()
        print("\n--- Enrollments ---")
        for row in rows:
            print(
                f"{row['enrollment_id']}: {row['enrollment_no']} | "
                f"{row['course_code']} {row['course_name']} | "
                f"Sem {row['semester']} ({row['academic_year']})"
            )
        enrollment_id = int(read_required("Enrollment ID: "))
        marks = Decimal(read_required("Marks obtained: "))
        max_marks = Decimal(input("Maximum marks [100]: ").strip() or "100")
        exam_type = input("Exam type [End Semester]: ").strip() or "End Semester"
        if max_marks <= 0 or marks < 0 or marks > max_marks:
            print("Marks must be between 0 and maximum marks.")
            return

        cursor.execute(
            """INSERT INTO Marks (enrollment_id, marks_obtained, max_marks, exam_type)
               VALUES (%s, %s, %s, %s)
               ON DUPLICATE KEY UPDATE
                 marks_obtained = VALUES(marks_obtained),
                 max_marks = VALUES(max_marks),
                 exam_type = VALUES(exam_type)""",
            (enrollment_id, marks, max_marks, exam_type),
        )
        connection.commit()
        print("Marks saved.")
    except (ValueError, InvalidOperation, Error) as exc:
        connection.rollback()
        print(f"Could not save marks: {exc}")
    finally:
        cursor.close()


def marks_report(connection):
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            """SELECT s.enrollment_no, s.full_name, c.course_code, c.course_name,
                      m.marks_obtained, m.max_marks, m.exam_type,
                      ROUND(m.marks_obtained / m.max_marks * 100, 2) AS percentage
               FROM Marks m
               JOIN Enrollments e ON m.enrollment_id = e.enrollment_id
               JOIN Students s ON e.student_id = s.student_id
               JOIN Courses c ON e.course_id = c.course_id
               ORDER BY s.full_name, c.course_name"""
        )
        rows = cursor.fetchall()
        print("\n--- Marks Report ---")
        if not rows:
            print("No marks have been recorded yet.")
        for row in rows:
            print(
                f"{row['enrollment_no']} | {row['full_name']} | "
                f"{row['course_code']} {row['course_name']} | "
                f"{row['marks_obtained']}/{row['max_marks']} "
                f"({row['percentage']}%) | {row['exam_type']}"
            )
    except Error as exc:
        print(f"Database error: {exc}")
    finally:
        cursor.close()


def main():
    try:
        connection = get_connection()
        if not connection.is_connected():
            print("Could not connect to MySQL.")
            return
        print("Connected to Student Management System database.")
    except (Error, ValueError) as exc:
        print(f"MySQL connection failed: {exc}")
        print("Check that MySQL is running and your .env settings are correct.")
        sys.exit(1)

    actions = {
        "1": add_student,
        "2": list_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": enroll_student,
        "7": record_marks,
        "8": marks_report,
    }

    try:
        while True:
            print(
                "\n========== STUDENT MANAGEMENT SYSTEM ==========\n"
                "1. Add student\n"
                "2. View all students\n"
                "3. Search student\n"
                "4. Update student\n"
                "5. Delete student\n"
                "6. Enroll student in a course\n"
                "7. Record / update marks\n"
                "8. View marks report\n"
                "0. Exit\n"
                "================================================"
            )
            choice = input("Enter your choice: ").strip()
            if choice == "0":
                print("Goodbye!")
                break
            action = actions.get(choice)
            if action:
                action(connection)
            else:
                print("Invalid choice. Please select 0-8.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
