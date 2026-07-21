# QUE-1
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display(self):
        print("Name : ",self.name)
        print("Age : ", self.age)
    
p1 = person("Sachi",8)
p2 = person("Priyal",21)
p1.display()
print()
p2.display()

# QUE-2
class counter:
    def __init__(self):
        self.count = 0
    def increment(self):
        self.count += 1
    def display(self):
        print("Count = ",self.count)
c = counter()
c.display()
c.increment()
c.increment()
c.display()

# QUE-3
class Demo:
    def show():
        print("Hello")
d = Demo()
d.show()
""" 
Reason = Python automatically passes the object as the first argument, so self is required.
"""

# QUE-4
class Book:
    def __init__(self):
        self.__title = ""
        self.__author = ""

    def setData(self, title, author):
        self.__title = title
        self.__author = author

    def getData(self):
        print("Title :", self.__title)
        print("Author : ", self.__author)

b = Book()
b.setData("Python","Guido")
b.getData()

# QUE-5
class Account:
    def __init__(self):
        self.__balance = 0

    def deposit(self,amount):
        self.__balance += amount

    def withdraw(self,amount):
        self.__balance -= amount

    def display(self):
        print("Balance = ", self.__balance)
a = Account()
a.deposit(5000)
a.withdraw(1500)
a.display()

# QUE-6
class Person:
    def __init__(self):
        self.__age = 0
    
    def setAge(self,age):
        if age>0:
            self.__age = age
        else:
            print("Invalid Age")

    def getAge(self):
        print("Age = ",self.__age)

p = Person()
p.setAge(20)
p.getAge()
p.setAge(-5)

# QUE-7
class Student:
    def __init__(self):
        self.__name = ""
        self.__m1 = 0
        self.__m2 = 0
        self.__m3 = 0

    def setData(self,name,m1,m2,m3):
        self.__name = name
        self.__m1 = m1
        self.__m2 = m2
        self.__m3 = m3

    def average(self):
        avg = (self.__m1 + self.__m2 + self.__m3)/3
        print("Average = ",avg)
        return avg
    
    def grade(self):
        avg = self.average()
        if avg>=75:
            print("Grade = A")
        elif avg>=60:
            print("Grade = B")
        elif avg>=40:
            print("Grade = C")
        else:
            print("Grade = Fail")

s = Student()
s.setData("Ami",90,76,65)
s.grade()