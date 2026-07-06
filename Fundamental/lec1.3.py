# QUE-1
a = input("Enter a value : ")

int1 = int(a)
print("Integer Value: ", int1, "Type:", type(int1))

float1 = float(a)
print("Float Value: ", float1, "Type:", type(float1))

str1 = str(a)
print("String Value: ", str1, "Type:", type(str1))

bool1 = bool(a)
print("Boolean Value:", bool1, "Type:", type(bool1))


# QUE-2
a = float(input("Enter a value: "))
b = int(a)

print("Floating point value: ", a)
print("Integer value: ", b)

print("The int() function removes the decimal part of the floating point number")


# QUE-3
a = input("Enter a boolean value(True or False): ")
b = a == "true"
c = int(b)
d = str(b)

print("Boolean Value: ", b)
print("Integer Value: ", c)
print("string Value: ", d)


# QUE-4
int_var = 10
float_var = 12.5
str_var = "Hello Python"
bool_var = True
list_var = [1, 2, 3, 4]
tuple_var = (10, 20, 30)
dict_var = {"name": "Priyal", "age": 20}

print("Int Variable:")
print("Value:", int_var)
print("Type:", type(int_var))
print("Memory Address:", id(int_var))

print("\nFloat Variable:")
print("Value:", float_var)
print("Type:", type(float_var))
print("Memory Address:", id(float_var))

print("\nStr Variable:")
print("Value:", str_var)
print("Type:", type(str_var))
print("Memory Address:", id(str_var))

print("\nBool Variable:")
print("Value:", bool_var)
print("Type:", type(bool_var))
print("Memory Address:", id(bool_var))

print("\nList Variable:")
print("Value:", list_var)
print("Type:", type(list_var))
print("Memory Address:", id(list_var))

print("\nTuple Variable:")
print("Value:", tuple_var)
print("Type:", type(tuple_var))
print("Memory Address:", id(tuple_var))

print("\nDictionary Variable:")
print("Value:", dict_var)
print("Type:", type(dict_var))
print("Memory Address:", id(dict_var))


# QUE-5
a = 100
b = 100

print("Value of a:", a)
print("Memory address of a:", id(a))

print("Value of b:", b)
print("Memory address of b:", id(b))

print("Do a and b have the same memory address?", id(a) == id(b))

a = 200

print("\nAfter modifying a:")

print("Value of a:", a)
print("Memory address of a:", id(a))

print("Value of b:", b)
print("Memory address of b:", id(b))

print("Do a and b have the same memory address now?", id(a) == id(b))


