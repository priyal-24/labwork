# QUE-1
first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")

print(f"Hello, {last_name}, {first_name}!")

# QUE-2
item = "apple"
price = 5.50

print(f"The price of {item} is {price} dollars.")

# QUE-3
text = input("Enter a string: ")

reverse = text[::-1]

print("Reversed String:", reverse)

if text == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")

# QUE-4
text = input("Enter a string: ")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title Case:", text.title())

# QUE-5
sentence = "Machine Learning and AI are trending"

position = sentence.find("AI")
print("Position of AI:", position)

new_sentence = sentence.replace("AI", "Artificial Intelligence")
print("After Replace:", new_sentence)

text = "data data mining and big data"

count = text.count("data")
print("Count of 'data':", count)

# QUE-6
fruits = "apple,banana,grapes"

fruit_list = fruits.split(",")

print("List:", fruit_list)

words = ["Python", "is", "awesome"]

sentence = " ".join(words)

print("Joined Sentence:", sentence)

text = """Python
Java
C++
HTML"""

lines = text.splitlines()

print("Lines:")

for line in lines:
    print(line)

# QUE-7
text = input("Enter a string: ")

if text.startswith("Hello"):
    print("Starts with Hello")
else:
    print("Does not start with Hello")

if text.endswith("World"):
    print("Ends with World")
else:
    print("Does not end with World")

string = "Data123#Science!"

result = ""

for ch in string:
    if ch.isalpha():
        result += ch

print("Alphabetic Characters:", result)

word = "Python"

print("Reversed String:", word[::-1])

