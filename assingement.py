# This is a single-line comment

"""
This is a multi-line comment
Python Basics Example Program
"""

name = "Durga Devi"
num = 8
status = True
letter = 'K'
marks = 81.5
salary = 18000

print("My Name is:", name)
print("Number:", num)
print("Boolean Value:", status)
print("Character:", letter)
print(name, "scored", marks, "marks and salary is", salary)

value = name   # Global variable

def display():
    value = name + " Local"   # Local variable
    print("Inside Function:", value)

display()
print("Outside Function:", value)