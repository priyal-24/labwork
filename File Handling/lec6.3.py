# QUE-1
try:
    num = int(input("Enter a number: "))
    if num < 0:
        raise ValueError("Negative number is not allowed.")
    print("You entered:", num)
except ValueError as e:
    print("Error:", e)

# QUE-2
def check_even(num):
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")
    if num % 2 != 0:
        raise ValueError("Number is odd.")
    return "Number is even."
try:
    n = int(input("Enter an integer: "))
    print(check_even(n))
except (TypeError, ValueError) as e:
    print("Error:", e)

# QUE-3
try:
    age = int(input("Enter your age: "))
    assert age > 18, "Age must be above 18."
    print("Access Granted.")
except AssertionError as e:
    print("AssertionError:", e)

# QUE-4
def check_palindrome(s):
    assert s != "", "Input string cannot be empty."
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a Palindrome")
try:
    text = input("Enter a string: ")
    check_palindrome(text)
except AssertionError as e:
    print("AssertionError:", e)

# QUE-5
class InsufficientBalanceError(Exception):
    pass
balance = 5000
def withdraw(amount):
    global balance
    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance!")
    balance -= amount
    print("Withdrawal Successful.")
    print("Remaining Balance:", balance)
try:
    amt = float(input("Enter withdrawal amount: "))
    withdraw(amt)
except InsufficientBalanceError as e:
    print("Error:", e)

# QUE-6
class InvalidEmailError(Exception):
    pass
def validate_email(email):
    if "@" not in email or not (email.endswith(".com") or email.endswith(".org")):
        raise InvalidEmailError("Invalid Email Address.")
    print("Valid Email")
try:
    email = input("Enter email: ")
    validate_email(email)
except InvalidEmailError as e:
    print("Error:", e)

# QUE-7
class InvalidGradeError(Exception):
    pass
try:
    grade = input("Enter grade: ")
    assert grade != "", "Grade cannot be empty."
    grade = float(grade)
    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")
    if grade < 40:
        raise InvalidGradeError("Failing Grade.")
    print("Valid Grade")
except (AssertionError, ValueError, InvalidGradeError) as e:
    print("Error:", e)

# QUE-8
class HighTemperatureError(Exception):
    pass
try:
    temp = float(input("Enter temperature in Celsius: "))
    assert -273 <= temp <= 10000, "Temperature out of valid range."
    if temp > 1000:
        raise HighTemperatureError("Temperature is unrealistically high.")
    fahrenheit = (temp * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)
except ValueError:
    print("Error: Please enter a valid number.")
except AssertionError as e:
    print("AssertionError:", e)
except HighTemperatureError as e:
    print("Error:", e)
