# PYTHON PRACTICAL ASSIGNMENT - 13 TASKS
# Run this file and choose a task from the menu.

# Task 1: Personal information using variables
def task1():
    name = "Your Name"
    age = 21
    course = "Artificial Intelligence and Data Science"
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


# Task 2: Arithmetic and comparison operations
def task2():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero.")
    print("Is first number greater?", a > b)
    print("Are numbers equal?", a == b)


# Task 3: Even or odd
def task3():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


# Task 4: Largest among three numbers
def task4():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))
    if a >= b and a >= c:
        largest = a
    elif b >= a and b >= c:
        largest = b
    else:
        largest = c
    print("Largest number:", largest)


# Task 5: Multiplication table
def task5():
    number = int(input("Enter a number: "))
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)


# Task 6: Reverse a string and check palindrome
def task6():
    word = input("Enter a word: ")
    reverse_word = word[::-1]
    print("Reverse:", reverse_word)
    if word.lower() == reverse_word.lower():
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")


# Task 7: CRUD operations using list and dictionary
def task7():
    students = []
    while True:
        print("\n1 Add  2 View  3 Update  4 Delete  5 Back")
        choice = input("Choice: ")
        if choice == "1":
            student = {
                "id": input("ID: "),
                "name": input("Name: ")
            }
            students.append(student)
            print("Added.")
        elif choice == "2":
            for student in students:
                print(student)
            if not students:
                print("No records.")
        elif choice == "3":
            sid = input("Enter ID to update: ")
            found = False
            for student in students:
                if student["id"] == sid:
                    student["name"] = input("New name: ")
                    found = True
                    print("Updated.")
                    break
            if not found:
                print("ID not found.")
        elif choice == "4":
            sid = input("Enter ID to delete: ")
            old_length = len(students)
            students = [s for s in students if s["id"] != sid]
            print("Deleted." if len(students) < old_length else "ID not found.")
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


# Task 8: Calculate marks, percentage and grade using functions
def calculate_percentage(marks):
    return sum(marks) / len(marks)


def find_grade(percentage):
    if percentage >= 75:
        return "Distinction"
    elif percentage >= 60:
        return "First Class"
    elif percentage >= 40:
        return "Pass"
    return "Fail"


def task8():
    marks = []
    for i in range(1, 4):
        marks.append(float(input("Enter subject " + str(i) + " marks out of 100: ")))
    percentage = calculate_percentage(marks)
    print("Total:", sum(marks), "out of", len(marks) * 100)
    print("Percentage:", percentage, "%")
    print("Grade:", find_grade(percentage))


# Task 9: Class named Student
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def display(self):
        print("Student ID:", self.student_id)
        print("Student Name:", self.name)


def task9():
    sid = input("Enter student ID: ")
    name = input("Enter student name: ")
    student = Student(sid, name)
    student.display()


# Task 10: Inheritance and polymorphism
class Person:
    def show_role(self):
        print("I am a person.")


class CollegeStudent(Person):
    def show_role(self):
        print("I am a college student.")


class Intern(Person):
    def show_role(self):
        print("I am an intern.")


def task10():
    people = [CollegeStudent(), Intern()]
    for person in people:
        person.show_role()


# Task 11: Store and retrieve records using file handling
def task11():
    filename = "student_records.txt"
    name = input("Enter student name to save: ")
    with open(filename, "a", encoding="utf-8") as file:
        file.write(name + "\n")
    print("Record saved.")
    print("Saved records:")
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())


# Task 12: Exception handling for invalid inputs
def task12():
    try:
        number = int(input("Enter a whole number: "))
        print("You entered:", number)
    except ValueError:
        print("Invalid input. Please enter a whole number.")
    finally:
        print("Input operation finished.")


# Task 13: Menu-driven application using functions and loops
def task13():
    while True:
        print("\n1 Say Hello  2 Show square  3 Exit")
        choice = input("Choice: ")
        if choice == "1":
            say_hello()
        elif choice == "2":
            show_square()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def say_hello():
    print("Hello! Welcome to Python.")


def show_square():
    try:
        number = float(input("Enter a number: "))
        print("Square:", number ** 2)
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = {
        "1": task1, "2": task2, "3": task3, "4": task4,
        "5": task5, "6": task6, "7": task7, "8": task8,
        "9": task9, "10": task10, "11": task11,
        "12": task12, "13": task13
    }

    while True:
        print("\n===== PYTHON PRACTICAL TASKS =====")
        for number in range(1, 14):
            print(str(number) + ". Task " + str(number))
        print("0. Exit")

        choice = input("Choose a task: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice in tasks:
            try:
                tasks[choice]()
            except ValueError:
                print("Invalid input. Please enter the correct data type.")
        else:
            print("Invalid task number.")


if __name__ == "__main__":
    main()
