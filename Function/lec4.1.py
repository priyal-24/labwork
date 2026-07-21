# QUE-1
a = [24,27,30,11,7]
print("Original List :",a)
print("Lenth of the list:",len(a))
print("Maximum number:",max(a))
print("Sorted in the list:",sorted(a))
print("Sum of the all variables:",sum(a))
print("Data type of numbers:",type(a))

# QUE-2
def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact*i
    return fact
num = int(input("Enter a num:"))
print("Factorial of",num, "is", factorial(num) )

# QUE-3
def squ_list(n):
    squ = [n**2 for n in n]
    return squ
n = [2,4,6,8,10]
r = squ_list(n)
print("Original list:",n)
print("Squared list:",r)

# QUE-4
def char(t):
    frequency = {}
    for ch in t:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1
    return frequency
string = input("Enter a string:")
r = char(string)
print("Character frequency:",r)

# QUE-5
def cube(n):
    return n ** 3
def apply_function(numbers, func):
    return [func(num) for num in numbers]
numbers = [1,2,3,4,5]
r = apply_function(numbers, cube)
print("Original list:",numbers)
print("Cube list:",r)

# QUE-6
def cal(*num):
    total = 0
    product = 1
    for num in num:
        total+=num
        product*=num
    return total,product
sum, product = cal(2,3,4,5)
print("Sum:",sum)
print("Product:",product)

# QUE-7
def stu(*name):
    if len(name)==0:
        print("The student list is empty")
    else:
        print("Student name:")
        for name in name:
            print(name)
stu("Alice", "Bob", "Charlie", "David")
stu()

# QUE-8
def filter_values(*args):
    strings = ()
    numbers = ()
    for item in args:
        if type(item) == str:
            strings += (item,)
        elif type(item) == int or type(item) == float:
            numbers += (item,)
    return strings, numbers
string_tuple, number_tuple = filter_values("Alice", 10, "Bob", 25, 3.5, "Python", 50)
print("Strings:",string_tuple)
print("Numbers:",number_tuple)

# QUE-9
def details(**kwargs):
    print("Person detail:")
    print("Name :",kwargs["name"])
    print("Age :", kwargs["age"])
    print("City :",kwargs["city"])
details(name="Priyal", age=20, city="Gandhinagar")

# QUE-10
def product_details(**kwargs):
    total_cost = kwargs["price"] * kwargs["quantity"]
    return f"Product: {kwargs['name']}\nPrice: {kwargs['price']}\nQuantity: {kwargs['quantity']}\nTotal Cost: {total_cost}"
result = product_details(name="Laptop", price=50000, quantity=2)
print(result)

# QUE-11
def employee_details(**kwargs):
    required_fields = ["name", "department", "salary"]
    for field in required_fields:
        if field not in kwargs:
            print(field, "is missing.")
            return
    print("Employee Details")
    print("Name:", kwargs["name"])
    print("Department:", kwargs["department"])
    print("Salary:", kwargs["salary"])
employee_details(name="Alice", department="IT", salary=50000)
employee_details(name="Bob", salary=40000)

# QUE-12
def area_rectangle(length, width):
    """
    Calculates the area of a rectangle.

    Parameters:
    length (float): Length of the rectangle.
    width (float): Width of the rectangle.

    Returns:
    float: Area of the rectangle.
    """
    return length * width
result = area_rectangle(10, 5)
print("Area of Rectangle:", result)
print("\nDocstring:")
print(area_rectangle.__doc__)

# QUE-13
def fibonacci(n):
    """
    Generates the Fibonacci sequence up to a given number.

    Parameters:
    n (int): The maximum number up to which the Fibonacci sequence is generated.

    Returns:
    list: A list containing the Fibonacci numbers up to the given number.

    Working:
    - The function starts with the first two Fibonacci numbers: 0 and 1.
    - It keeps generating the next number by adding the previous two numbers.
    - The process continues until the next Fibonacci number becomes greater than the given number.
    - Finally, the list of Fibonacci numbers is returned.
    """
    a = 0
    b = 1
    fib = []
    while a <= n:
        fib.append(a)
        a, b = b, a + b
    return fib
num = int(input("Enter a number: "))
result = fibonacci(num)
print("Fibonacci Sequence:", result)
print("\nDocstring:")
print(fibonacci.__doc__)