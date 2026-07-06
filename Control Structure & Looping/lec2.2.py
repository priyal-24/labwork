# QUE-1
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b:
    if a > c:
        print("Maximum number is:", a)
    else:
        print("Maximum number is:", c)
else:
    if b > c:
        print("Maximum number is:", b)
    else:
        print("Maximum number is:", c)

# QUE-2
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a < b:
    if a < c:
        print("Minimum number is:", a)
    else:
        print("Minimum number is:", c)
else:
    if b < c:
        print("Minimum number is:", b)
    else:
        print("Minimum number is:", c)

# QUE-3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

if a > b:
    if a > c:
        if a > d:
            print("Maximum number is:", a)
        else:
            print("Maximum number is:", d)
    else:
        if c > d:
            print("Maximum number is:", c)
        else:
            print("Maximum number is:", d)
else:
    if b > c:
        if b > d:
            print("Maximum number is:", b)
        else:
            print("Maximum number is:", d)
    else:
        if c > d:
            print("Maximum number is:", c)
        else:
            print("Maximum number is:", d)

# QUE-4
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+,-,*,/): ")

match op:
    case "+":
        print("Result =", num1 + num2)

    case "-":
        print("Result =", num1 - num2)

    case "*":
        print("Result =", num1 * num2)

    case "/":
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Division by zero is not allowed.")

    case _:
        print("Invalid Operator")

# QUE-5
print("1. Sandwich")
print("2. Pizza")
print("3. Burger")

choice = int(input("Enter your choice: "))

match choice:

    case 1:
        print("Sandwich Ordered")

    case 2:
        print("Pizza Types")
        print("1. Thin Crust Pizza")
        print("2. Cheese Burst Pizza")
        print("3. Fresh Dough Pizza")

        pizza = int(input("Select Pizza Type: "))

        match pizza:
            case 1:
                print("Thin Crust Pizza Ordered")
            case 2:
                print("Cheese Burst Pizza Ordered")
            case 3:
                print("Fresh Dough Pizza Ordered")
            case _:
                print("Invalid Pizza Choice")

    case 3:
        print("Burger Ordered")

    case _:
        print("Invalid Choice")

# QUE-6
print("1. English")
print("2. Hindi")
print("3. Gujarati")

language = int(input("Select Language: "))

match language:

    case 1:
        print("English Menu")
        print("1. Check Balance")
        print("2. Recharge")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                print("Your balance is Rs.250")
            case 2:
                print("Recharge Successful")
            case _:
                print("Invalid Choice")

    case 2:
        print("Hindi Menu")
        print("1. Check Balance")
        print("2. Recharge")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                print("Your balance is Rs.250")
            case 2:
                print("Recharge Successful")
            case _:
                print("Invalid Choice")

    case 3:
        print("Gujarati Menu")
        print("1. Check Balance")
        print("2. Recharge")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                print("Your balance is Rs.250")
            case 2:
                print("Recharge Successful")
            case _:
                print("Invalid Choice")

    case _:
        print("Invalid Language")