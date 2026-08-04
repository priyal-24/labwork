# QUE-1
import math_utils
a = 10
b = 20
print("Add: ", math_utils.add(a,b))
print("Sub: ", math_utils.sub(a,b))
print("Mul: ", math_utils.mul(a,b))
print("Div: ", math_utils.div(a,b))

# QUE-2
import math as m
print("Square root of 49: ", m.sqrt(49))
angle = m.radians(90)
print("Sin 90: ", m.sin(angle))

# QUE-3
import string_utils
text = input("Enter a string: ")
print("No of vowels: ", string_utils.count_vowels(text))

# QUE-4
def greet(name):
    print("Hello", name)
if __name__ == "__main__":
    print("This script is executed directly.")
    greet("Priyal")
else:
    print("This script is imported as a module.")

# QUE-5
import helper
helper.display()
print("Main program executed")

# QUE-6
import circle
import rectangle
print("Circle Area:", circle.area(5))
print("Circle Circumference:", circle.circumference(5))

print("Rectangle Area:", rectangle.area(10, 5))
print("Rectangle Perimeter:", rectangle.perimeter(10, 5))

# QUE-7
import file_utils
import date_utils
file_utils.write_file("demo.txt", "Hello Priyal")
print(file_utils.read_file("demo.txt"))
days = date_utils.days_between("01-01-2026", "10-01-2026")
print("Days Between:", days)

# QUE-8
import math
print("Math module functions: ")
print(dir(math))

class students:
    def __init__(self):
        self.name = "Priyal"
        self.age = 21
obj = students()
print("\nStudent Object Attributes:")
print(dir(obj))

# QUE-9
from geometry import *
print("Circle Area:", area_circle(5))
print("Circle Circumference:", circumference(5))

print("Triangle Area:", area_triangle(10, 8))
print("Triangle Perimeter:", perimeter(3, 4, 5))