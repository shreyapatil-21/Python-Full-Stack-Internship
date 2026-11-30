
# Student Records - Day 4
# Python Collections and Data Processing

# Student records using a dictionary
students = {
    101: {"name": "Rahul", "marks": 85},
    102: {"name": "Priya", "marks": 92},
    103: {"name": "Amit", "marks": 76},
    104: {"name": "Sneha", "marks": 88}
}


# Function to display all student records
def display_students():
    print("\n===== ALL STUDENT RECORDS =====")

    for roll_no, details in students.items():
        print("Roll Number:", roll_no)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("--------------------")


# Function to search student by roll number
def search_student(roll_no):
    print("\n===== SEARCH STUDENT =====")

    if roll_no in students:
        print("Name:", students[roll_no]["name"])
        print("Marks:", students[roll_no]["marks"])
    else:
        print("Student not found!")


# Function to sort students by name
def sort_by_name():
    print("\n===== STUDENTS SORTED BY NAME =====")

    sorted_students = sorted(
        students.items(),
        key=lambda item: item[1]["name"]
    )

    for roll_no, details in sorted_students:
        print(roll_no, details["name"], details["marks"])


# Function to calculate average marks
def calculate_average():
    marks = [details["marks"] for details in students.values()]
    average = sum(marks) / len(marks)
    print("\nAverage Marks:", average)


# Main Program
display_students()

search_student(102)

sort_by_name()

calculate_average()


# Exception Handling
print("\n===== EXCEPTION HANDLING =====")

try:
    roll_no = int(input("Enter roll number to search: "))
    search_student(roll_no)

except ValueError:
    print("Please enter a valid number!")


print("\n===== STUDENT RECORD PROGRAM COMPLETED =====")
