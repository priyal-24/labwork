# QUE-1
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")

# QUE-2
age = int(input("Enter your age: "))

if age >= 0:
    if age <= 12:
        print("Child")
    else:
        if age <= 19:
            print("Teenager")
        else:
            if age <= 59:
                print("Adult")
            else:
                print("Senior")
else:
    print("Invalid Age")

# QUE-3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)

# QUE-4
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Neutral Number")