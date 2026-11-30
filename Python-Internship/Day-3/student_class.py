
# Student Class - Day 3
# Demonstrating Classes, Objects, Constructor and Inheritance

# 1. Creating a Student Class
class Student:

    # Constructor
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    # Method to display student details
    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)

    # Method to check result
    def check_result(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


# 2. Creating Objects
student1 = Student("Rahul", 101, 85)
student2 = Student("Priya", 102, 35)

print("===== STUDENT 1 DETAILS =====")
student1.display_details()
student1.check_result()

print("\n===== STUDENT 2 DETAILS =====")
student2.display_details()
student2.check_result()


# 3. Inheritance
class EngineeringStudent(Student):

    def __init__(self, name, roll_no, marks, branch):
        super().__init__(name, roll_no, marks)
        self.branch = branch

    def display_branch(self):
        print("Branch:", self.branch)


print("\n===== ENGINEERING STUDENT =====")

student3 = EngineeringStudent("Amit", 103, 90, "Computer Engineering")
student3.display_details()
student3.display_branch()
student3.check_result()
