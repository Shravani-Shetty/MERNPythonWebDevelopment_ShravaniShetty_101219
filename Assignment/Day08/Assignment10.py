print("Q1.List")

l1 = [10, 20, 30, 40, 50]

print(l1)

l1.append(60)
print("After Adding:",l1)

l1.remove(30)
print("After Removing:",l1)

print("Updated List:",l1)


print("Q2.Tuple")

t1 = ("Shreya", 126, "SY B.Tech", 89)

print("Student Details:", t1)

print("Name:", t1[0])
print("Roll Number:", t1[1])
print("Standard:", t1[2])
print("Marks:", t1[3])

try:
    t1[3] = 90
except TypeError as e:
    print("Error:", e)

print("Q3.Set")

s1 = {10, 20, 30, 20, 40, 10}

print("Original Set:", s1)

s1.add(50)
print("After Adding:",s1)

s1.remove(30)
print("After Removing:", s1)

print("Q4.Dictionary")

student = {
    "Name": "Asiya",
    "Roll Number": 135,
    "Standard": "SY B.Tech",
    "Marks": 85
}

print("Student Information:", student)

print("\nKeys and Values:")
for key, value in student.items():
    print(key, ":", value)

student["Marks"] = 90
print("\nAfter Updating Marks:", student)

student["City"] = "Pune"
print("\nAfter Adding New Key:", student)

print("Q5.List of lists")

marks = [
    [80, 85, 90],
    [75, 88, 92],
    [70, 82, 86]
]

print("Student Marks:", marks)

print("Second Student Marks:", marks[1])

print("Third Subject Marks of First Student:", marks[0][2])

print("Q6.Iteration on collections")

numbers = [10, 20, 30, 40, 50]

total = 0

print("List Elements:")

for num in numbers:
    print(num)
    total = total + num

print("Sum of All Elements:", total)

print("Q7.Import")

import math

num = 25
result = math.sqrt(num)
print("Square Root of", num, ":", result)

num = 5
result = math.factorial(num)
print("Factorial of", num, ":", result)

print("Q8.Import function from another file ")

from pkg.operation import addition, subtraction

result1 = addition(10, 5)
print("Addition:", result1)

result2 = subtraction(10, 5)
print("Subtraction:", result2)

print("Q9.Practice")

subjects = {
    "Python": [85, 90, 80],
    "Java": [75, 88, 92],
    "DBMS": [80, 85, 95],
    "CN": [70, 82, 86]
}

for subject, marks in subjects.items():
    print(subject, ":", marks)