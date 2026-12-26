# EXTRA PYTHON CONCEPTS FROM THE ASSIGNMENT
# Run: python concepts_demo.py
# This file demonstrates concepts that are not needed as separate menu options
# in the main Student Management System.

import re
from datetime import datetime


def show_match_case():
    choice = input("Enter 1, 2 or 3: ")
    match choice:
        case "1":
            print("You selected Student Registration.")
        case "2":
            print("You selected Attendance.")
        case "3":
            print("You selected Marks.")
        case _:
            print("Invalid choice.")


def show_data_structures():
    # Tuple: ordered and cannot be changed
    courses = ("Python", "AI", "Data Science")
    print("Tuple:", courses)

    # Set: stores unique values
    departments = {"AI", "Computer", "AI"}
    print("Set (duplicates removed):", departments)

    # Dictionary comprehension
    marks = {"Asha": 85, "Ravi": 72, "Neha": 91}
    passed_students = {name: mark for name, mark in marks.items() if mark >= 40}
    print("Dictionary comprehension:", passed_students)

    # List comprehension
    squares = [number * number for number in range(1, 6)]
    print("List comprehension:", squares)


def show_functions():
    # Lambda function
    square = lambda number: number * number
    print("Square using lambda:", square(5))

    # Recursion: a function calling itself
    def factorial(number):
        if number <= 1:
            return 1
        return number * factorial(number - 1)

    print("Factorial of 5 using recursion:", factorial(5))


def show_oop():
    # Encapsulation: keep data and methods together in a class.
    class StudentRecord:
        def __init__(self, name):
            self.__name = name

        def get_name(self):
            return self.__name

    # Abstraction: user calls a simple method without needing its internal steps.
    class Report:
        def create_report(self):
            print("Report created.")

    record = StudentRecord("Asha")
    report = Report()
    print("Student name:", record.get_name())
    report.create_report()


def show_advanced():
    # Regular expression: check a simple email pattern
    email = input("Enter an email address: ")
    if re.match(r"^[\w.-]+@[\w.-]+\.\w+$", email):
        print("Email format looks valid.")
    else:
        print("Email format is not valid.")

    # Date and time
    print("Current date and time:", datetime.now())

    # Iterator
    names = ["Asha", "Ravi", "Neha"]
    name_iterator = iter(names)
    print("First name from iterator:", next(name_iterator))

    # Generator
    def student_names():
        yield "Asha"
        yield "Ravi"
        yield "Neha"

    print("Names from generator:")
    for name in student_names():
        print(name)


def main():
    while True:
        print("\\n===== EXTRA PYTHON CONCEPTS =====")
        print("1. Match-case")
        print("2. Tuple, set and comprehensions")
        print("3. Lambda and recursion")
        print("4. Encapsulation and abstraction")
        print("5. Regular expression, date/time, iterator and generator")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            show_match_case()
        elif choice == "2":
            show_data_structures()
        elif choice == "3":
            show_functions()
        elif choice == "4":
            show_oop()
        elif choice == "5":
            show_advanced()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
