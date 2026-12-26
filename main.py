import json
import os

FILE_NAME = "students.json"


class Student:
    """Stores and manages one student's information."""

    def __init__(self, student_id, name, course, email):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.email = email
        self.internship = ""
        self.attendance = []
        self.marks = []

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "course": self.course,
            "email": self.email,
            "internship": self.internship,
            "attendance": self.attendance,
            "marks": self.marks
        }


def load_students():
    """Read student records from the JSON file."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read the data file. Starting with an empty list.")
        return []


def save_students(students):
    """Save all student records in the JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def find_student(students, student_id):
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None


def register_student(students):
    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student(students, student_id):
        print("This student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()
    email = input("Enter email: ").strip()

    if not name or not course or not email:
        print("All fields are required.")
        return

    student = Student(student_id, name, course, email)
    students.append(student.to_dict())
    save_students(students)
    print("Student registered successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n----- STUDENT DETAILS -----")
    for student in students:
        print("ID:", student["student_id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Internship:", student["internship"] or "Not registered")
        print("Attendance:", len(student["attendance"]), "record(s)")
        print("Marks:", student["marks"] or "Not entered")
        print("---------------------------")


def search_student(students):
    student_id = input("Enter student ID to search: ").strip()
    student = find_student(students, student_id)

    if student:
        print("\nStudent found:")
        print("ID:", student["student_id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Internship:", student["internship"] or "Not registered")
        print("Attendance:", student["attendance"])
        print("Marks:", student["marks"])
    else:
        print("Student not found.")


def update_student(students):
    student_id = input("Enter student ID to update: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    print("Press Enter to keep the old value.")
    name = input("New name (" + student["name"] + "): ").strip()
    course = input("New course (" + student["course"] + "): ").strip()
    email = input("New email (" + student["email"] + "): ").strip()

    if name:
        student["name"] = name
    if course:
        student["course"] = course
    if email:
        student["email"] = email

    save_students(students)
    print("Student details updated.")


def delete_student(students):
    student_id = input("Enter student ID to delete: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    students.remove(student)
    save_students(students)
    print("Student record deleted.")


def register_internship(students):
    student_id = input("Enter student ID: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    internship = input("Enter internship program/company name: ").strip()
    if not internship:
        print("Internship name cannot be empty.")
        return

    student["internship"] = internship
    save_students(students)
    print("Internship registration completed.")


def manage_attendance(students):
    student_id = input("Enter student ID: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    date = input("Enter date (for example, 26-12-2026): ").strip()
    status = input("Enter attendance (Present/Absent): ").strip().capitalize()

    if status not in ["Present", "Absent"]:
        print("Please enter Present or Absent.")
        return

    student["attendance"].append({"date": date, "status": status})
    save_students(students)
    print("Attendance saved.")


def manage_marks(students):
    student_id = input("Enter student ID: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    subject = input("Enter subject name: ").strip()

    try:
        marks = float(input("Enter marks out of 100: "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter marks as a number.")
        return

    student["marks"].append({"subject": subject, "marks": marks})
    save_students(students)

    all_marks = [item["marks"] for item in student["marks"]]
    percentage = sum(all_marks) / len(all_marks)

    if percentage >= 75:
        grade = "Distinction"
    elif percentage >= 60:
        grade = "First Class"
    elif percentage >= 40:
        grade = "Pass"
    else:
        grade = "Needs Improvement"

    print("Marks saved.")
    print("Average percentage:", round(percentage, 2), "%")
    print("Performance:", grade)


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT & INTERNSHIP MANAGEMENT SYSTEM =====")
        print("1. Register Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Register Internship")
        print("7. Manage Attendance")
        print("8. Manage Marks and Performance")
        print("9. Exit")

        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                register_student(students)
            elif choice == "2":
                view_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students)
            elif choice == "6":
                register_internship(students)
            elif choice == "7":
                manage_attendance(students)
            elif choice == "8":
                manage_marks(students)
            elif choice == "9":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Please select 1 to 9.")
        except (OSError, TypeError, KeyError) as error:
            print("An error occurred:", error)


if __name__ == "__main__":
    main()
