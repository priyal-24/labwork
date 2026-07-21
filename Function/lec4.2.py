# QUE-1
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("Factorial =", factorial(num))

# QUE-2
def fibonacci(n):
    if n < 0:
        return "Invalid input"
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter n: "))
print("Fibonacci =", fibonacci(n))

# QUE-3
def reverse_string(s):
    if len(s) == 0:
        return s
    return reverse_string(s[1:]) + s[0]

text = input("Enter a string: ")
print("Reversed string:", reverse_string(text))

# QUE-4
def digit_sum(n):
    if n < 10:
        return n

    total = sum(int(d) for d in str(n))
    return digit_sum(total)

num = int(input("Enter a number: "))
print("Result:", digit_sum(num))

# QUE-5
def is_prime(n, i=2):
    if n < 2:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return is_prime(n, i + 1)

def print_primes(start, end):
    if start > end:
        return
    if is_prime(start):
        print(start)
    print_primes(start + 1, end)

a = int(input("Enter start: "))
b = int(input("Enter end: "))
print_primes(a, b)

# QUE-6
numbers = [1, 2, 3, 4, 5]
square = lambda x: x ** 2
result = list(map(square, numbers))
print(result)

# QUE-7
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# QUE-8
largest = lambda a, b, c: max(a, b, c)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest =", largest(a, b, c))

# QUE-9
count = 0

def display():
    global count
    count += 1
    print("Function called", count, "times")

display()
display()
display()

# QUE-10
total = 0

def add_number(num):
    global total
    total += num

n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter number: "))
    add_number(num)

print("Total Sum =", total)

# QUE-11
username = "Guest"

def update_username():
    global username
    username = input("Enter new username: ")

print("Old Username:", username)
update_username()
print("Updated Username:", username)

# QUE-12
value = 0

def initialize():
    global value
    value = int(input("Enter initial value: "))

def increment():
    global value
    n = int(input("Enter increment value: "))
    value += n

initialize()
increment()
print("Updated Value =", value)

# QUE-13
x = 100

def show():
    x = 50
    print("Local x =", x)

show()
print("Global x =", x)

# QUE -14
def calculate(lst):
    return sum(lst), max(lst), min(lst)

numbers = [10, 20, 30, 40, 50]

total, maximum, minimum = calculate(numbers)

print("Sum =", total)
print("Maximum =", maximum)
print("Minimum =", minimum)

# QUE-15
def rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

l = float(input("Enter length: "))
w = float(input("Enter width: "))

area, perimeter = rectangle(l, w)

print("Area =", area)
print("Perimeter =", perimeter)

# QUE-16
def square_cube(n):
    return n ** 2, n ** 3

num = int(input("Enter a number: "))

square, cube = square_cube(num)

print("Square =", square)
print("Cube =", cube)

# QUE-17
def split_string(text):
    vowels = ""
    others = ""

    for ch in text:
        if ch.lower() in "aeiou":
            vowels += ch
        else:
            others += ch

    return vowels, others

text = input("Enter a string: ")

v, o = split_string(text)

print("Vowels :", v)
print("Remaining Characters :", o)

# QUE-18
def separate_words(words):
    vowel_words = []
    consonant_words = []

    for word in words:
        if word[0].lower() in "aeiou":
            vowel_words.append(word)
        else:
            consonant_words.append(word)

    return vowel_words, consonant_words

words = input("Enter words separated by space: ").split()

vowels, consonants = separate_words(words)

print("Words starting with vowels:", vowels)
print("Words starting with consonants:", consonants)