# QUE-1
try:
    n1 = int(input("Enter a n1 : "))
    n2 = int(input("Enter a n2 : "))
    n = n1 / n2
    print("Result =", n)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# QUE-2
list = [10,20,30,40]
try :
    print(list[10])
except IndexError:
    print("Error: List index out of range.")

# QUE-3
try:
    fname = input("Enter file name: ")
    file = open(fname, "r")
except FileNotFoundError:
    print("Error: File not found.")
else:
    print("File content:")
    print(file.read())
    file.close()

# QUE-4
try:
    text = "Python"
    print(text[10])
except IndexError:
    print("Error: String index out of range.")
else:
    print("Character accessed successfully.")

# QUE-5
file = None
try:
    file = open("sample.txt","r")
    print(file.read())
except FileNotFoundError:
    print("Error: File does not exist.")
finally:
    if file:
        file.close()
        print("File closed.")

# QUE-6
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result = ", a/b)
except ValueError:
    print("Error: Invalid input.")
except ZeroDivisionError:
    print("Error : Cannot divide by zero.")
finally:
    print("Program execution completed.")

# QUE-7
import math
try:
    num = int(input("Enter a number:"))
    if num < 0:
        raise ValueError("Negative number")
    root = math.sqrt(num)
except ValueError:
    print("Error: Please enter a non-negative number.")
else:
    print("Square Root = ",root)
finally:
    print("Execution complete.")