# QUE-1
print("Apple","Banana","Mango",sep="|")
print("Welcome to python", end=">>>")
print("Programming")


# QUE-2
n = input("Enter a Name : ")
a = input("Enter a Age : ")
h = input("Enter a Hobby : ")

print(f"Hello, {n}! At {a}, enjoying {h} sounds fun!")


# QUE-3
a = int(input("Enter a num value of a : "))
b = int(input("Enter a num value of b : "))

sum = a+b
print(sum)

sub = a-b
print(sub)

mul = a*b
print(mul)

div = a/b
print(div)

floor = a//b
print(floor)

mod = a%b
print(mod)

expo = a**b
print(expo)


# QUE-4
int1 = 4
float1 = 2.2
string = "python"
boolean1 = True
complex1 = 3 + 4j

print("Integer Value: ", int1)
print("Type: ", type(int1))

print("\nFloat Value: ", float1)
print("Type: ", type(float1))

print("\nString Value: ", string)
print("Type: ", type(string))

print("\nBoolean Value: ", boolean1)
print("Type: ", type(boolean1))

print("\nComplex Value: ", complex1)
print("Type: ", type(complex1))


# QUE-5
height = input("Enter your height in cm: ")
weight = input("Enter your weight in kg: ")

print(f"Your height is {height} cm and your weight is {weight} kg.")


# QUE-6
value1 = input("Enter first boolean value (True/False): ")
value2 = input("Enter second boolean value (True/False): ")

bool1 = value1 == "True"
bool2 = value2 == "True"

print("AND Operator:", bool1 and bool2)
print("OR Operator:", bool1 or bool2)
print("NOT Operator on first value:", not bool1)
print("NOT Operator on second value:", not bool2)

# QUE-7
num = 10
print("Initial value:", num)

num += 5
print("After += 5 :", num)

num -= 3
print("After -= 3 :", num)

num *= 2
print("After *= 2 :", num)

num /= 4
print("After /= 4 :", num)

