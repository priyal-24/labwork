# QUE-1
import math
num = int(input("Enter a number: "))
print("Square Root:", math.sqrt(num))
print("Factorial:", math.factorial(num))
power = int(input("Enter power: "))
print("Power:", math.pow(num, power))

# QUE-2
import math
radius = float(input("Enter radius: "))
area = math.pi * radius * radius
print("Area of Circle:", area)
num = float(input("Enter a positive number: "))
print("Natural Logarithm:", math.log(num))

# QUE-3
import math
angle = float(input("Enter angle in degrees: "))
radian = math.radians(angle)
print("Sin =", math.sin(radian))
print("Cos =", math.cos(radian))
print("Tan =", math.tan(radian))

# QUE-4
import math
num = float(input("Enter a number: "))
print("Ceiling Value:", math.ceil(num))
print("Floor Value:", math.floor(num))
print("Absolute Value:", math.fabs(num))

# QUE-5
import random
numbers = []
for i in range(10):
    numbers.append(random.randint(1, 100))
print("Random Numbers:", numbers)

# QUE-6
import random
print("Dice Roll:", random.randint(1, 6))
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(numbers)
print("Shuffled List:", numbers)

# QUE-7
import random
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
item = random.choice(fruits)
print("Selected Item:", item)

# QUE-8
import random
choices = ["Rock", "Paper", "Scissors"]
computer = random.choice(choices)
user = input("Enter Rock, Paper or Scissors: ").capitalize()
print("Computer Chose:", computer)
if user == computer:
    print("Match Draw")
elif (user == "Rock" and computer == "Scissors") or \
     (user == "Paper" and computer == "Rock") or \
     (user == "Scissors" and computer == "Paper"):
    print("You Win!")
elif user in choices:
    print("Computer Wins!")
else:
    print("Invalid Choice")