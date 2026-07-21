# QUE-1
def add(a,b):
    return a+b
print(add(10,20))
print(add("Hello","World"))


# QUE-2
class Shape:
    def area(self):
        print("Area of Shape")

class Circle(Shape):
    def __init__(self,r):
        self.r = r
    def area(self):
        print("Area of Circle = ", 3.14*self.r*self.r)
    
class Rectangle(Shape):
    def __init__(self,l,b):
        self.l = l
        self.b = b
    def area(self):
        print("Area of Rectangle = ",self.l*self.b)

c = Circle(5)
r = Rectangle(4,6)
c.area()
r.area()


# QUE-3
def display_length(data):
    print("Length = ", len(data))

s = "Python"
l = [10,20,30]
d = {"A":1, "B":2, "C":3}

display_length(s)
display_length(l)
display_length(d)


# QUE-4
class Transport:
    def travel(self):
        print("Travelling")

class Train(Transport):
    def travel(self):
        print("Train travels on tracks")

class Plane(Transport):
    def travel(self):
        print("Plane flies in the sky")

t = Train()
p = Plane()
t.travel()
p.travel()


# QUE=5
class Calculator:
    def multiply(self,a,b,c=1):
        return a*b*c
obj = Calculator()
print(obj.multiply(2,3))
print(obj.multiply(2,3,4))


# QUE-6
class Animal:
    def speak(Self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(Self):
        print("Dog says : Bark")

class Cat(Animal):
    def speak(Self):
        print("Cat says : Meow")

d = Dog()
c = Cat()
d.speak()
c.speak()


# QUE-7
class Shape:
    @staticmethod
    def area(redius = None, length = None, breadth = None):
        if redius is not None:
            print("Area of Circle = ",3.14*redius*redius)
        elif length is not None and breadth is not None:
            print("Area of Rectangle = ",length*breadth)

Shape.area(redius=5)
Shape.area(length=4,breadth=6)


# QUE-8
class Vehicle:
    def start(self):
        print("Vehicle starts.")
class Bike(Vehicle):
    def start(self):
        print("Bike starts with self-start button.")
class Car(Vehicle):
    def start(self):
        print("Car starts with key or push button.")

b = Bike()
c = Car()
b.start()
c.start()


# QUE-9
class Printer:
    def print_data(self, text=None, number=None):
        if text is not None and number is not None:
            print("String:", text)
            print("Integer:", number)
        elif text is not None:
            print("String:", text)
        elif number is not None:
            print("Integer:", number)
        else:
            print("Nothing to print.")

p = Printer()
p.print_data(text="Hello")
p.print_data(number=100)
p.print_data(text="Python", number=200)


# QUE-10
class Person:
    pass
class Student(Person):
    pass

print("Is Student subclass of Person?")
print(issubclass(Student, Person))


# QUE-11
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)

m = Manager("Priyal", 50000, "IT")
m.display()


# QUE-12
class Grandparent:
    pass
class Parent(Grandparent):
    pass
class Child(Parent):
    pass

print("Child is subclass of Parent:", issubclass(Child, Parent))
print("Child is subclass of Grandparent:", issubclass(Child, Grandparent))
print("Parent is subclass of Grandparent:", issubclass(Parent, Grandparent))


# QUE-13
class Base:
    def display(self):
        print("Display method of Base class")
class Derived(Base):
    def display(self):
        super().display()
        print("Display method of Derived class")

d = Derived()
d.display()


# QUE-14
class User:
    def __init__(self, username):
        self.username = username
class Admin(User):
    def __init__(self, username, role):
        super().__init__(username)
        self.role = role
    def display(self):
        print("Username:", self.username)
        print("Role:", self.role)

a = Admin("Priyal", "Administrator")
a.display()