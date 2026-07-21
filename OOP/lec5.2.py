# QUE-1
class Demo:
    def __init__(self,name):
        self.name = name
        print(self.name, "object created")

    def __del__(self):
        print(self.name, "object deleted")

obj1 = Demo("Object1")
obj2 = Demo("Object2")
obj3 = Demo("Object3")
del obj1
del obj2
del obj3


# QUE-2
class Animal:
    def __init__(self,name):
        self.name = name

    def display(self):
        print("Animal Name : ", self.name)

a1 = Animal("Tiger")
a1.display()


# QUE-3
class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        print("Area = ", self.length*self.width)

r1 = Rectangle(10,5)
r1.area()


# QUE-4
class Employee:
    def __init__(self):
        self.name = "Priyal"
        self.id = 101
        print("Employee Created")
    
    def display(self):
        print("Name : ", self.name)
        print("ID : ", self.id)

    def __del__(self):
        print("Goodbye! Employee object deleted.")

e1 = Employee()
e1.display()
del e1


# QUE-5
class Student:
    def __init__(self,name,roll,marks):
        self.name = name
        self.roll = roll
        self.marks = marks
    
    def display(self):
        print("Name : ",self.name)
        print("Roll : ",self.roll)
        print("Marks : ",self.marks)

s1 = Student("Priyal",1,90)
s1.display()