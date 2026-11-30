
# Python Basics - Day 2

print("===== PYTHON PROGRAMMING BASICS =====")

# 1. Variables and Data Types
name = "Rahul"
age = 21
marks = 85.5
is_student = True

print("\n1. Variables and Data Types")
print("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("Is Student:", is_student)

# 2. Operators
a = 10
b = 5

print("\n2. Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

# 3. User Input and Output
print("\n3. User Input")
user_name = input("Enter your name: ")
print("Welcome", user_name)

# 4. Conditional Statements
number = int(input("\nEnter a number: "))

if number % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

# 5. Largest of Three Numbers
x = 10
y = 25
z = 15

print("\n4. Largest of Three Numbers")
if x >= y and x >= z:
    print("Largest number:", x)
elif y >= x and y >= z:
    print("Largest number:", y)
else:
    print("Largest number:", z)

# 6. For Loop
print("\n5. For Loop")
for i in range(1, 6):
    print(i)

# 7. While Loop
print("\n6. While Loop")
count = 1
while count <= 5:
    print(count)
    count += 1

# 8. Multiplication Table
table_number = 5

print("\n7. Multiplication Table of", table_number)
for i in range(1, 11):
    print(table_number, "x", i, "=", table_number * i)

print("\n===== END OF PYTHON BASICS =====")
