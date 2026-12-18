
import json
import os

FILE_NAME = "students.json"


# Read student records from file
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read file. Starting with empty records.")

    return []


# Save student records to file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add a new student
def add_student(students):
    try:
        student_id = input("Enter student ID: ")

        if any(s["id"] == student_id for s in students):
            print("Student ID already exists!")
            return

        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        student = {
            "id": student_id,
            "name": name,
            "marks": marks
        }

        students.append(student)
        save_students(students)
        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Enter marks as a number.")
    except OSError:
        print("Unable to save the file.")


# Display all students
def display_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print(student)


# Search student by ID or name
def search_student(students):
    search_value = input("Enter student ID or name: ").strip().lower()

    results = [
        s for s in students
        if s["id"].lower() == search_value
        or s["name"].lower() == search_value
    ]

    if results:
        for student in results:
            print(student)
    else:
        print("Student not found!")


# Sort students by name or marks
def sort_students(students):
    print("1. Sort by Name")
    print("2. Sort by Marks")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            sorted_students = sorted(
                students, key=lambda s: s["name"].lower()
            )
        elif choice == 2:
            sorted_students = sorted(
                students, key=lambda s: s["marks"], reverse=True
            )
        else:
            print("Invalid choice!")
            return

        display_students(sorted_students)

    except ValueError:
        print("Please enter a valid number.")


# Main program
students = load_students()

while True:
    print("\n===== STUDENT RECORDS SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Sort Students")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student(students)

        elif choice == 2:
            display_students(students)

        elif choice == 3:
            search_student(students)

        elif choice == 4:
            sort_students(students)

        elif choice == 5:
            save_students(students)
            print("Data saved. Exiting program.")
            break

        else:
            print("Invalid choice! Select from 1 to 5.")

    except ValueError:
        print("Please enter a number.")
