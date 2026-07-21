# QUE-1
class Parent:
    def display(self):
        print("This is parent class")
class Child(Parent):
    pass

obj = Child()
obj.display()


# QUE-2
class Teacher:
    def teach(self):
        print("Teaching students")
class Administrator:
    def manage(self):
        print("Managing school")
class Headmaster(Teacher, Administrator):
    pass

h = Headmaster()
h.teach()
h.manage()


# QUE-3
class Grandparent:
    def show1(self):
        print("I am grandparent")
class Parent(Grandparent):
    def show2(self):
        print("I am parent")
class Child(Parent):
    def show3(self):
        print("I am child")

c = Child()
print(c.show1())  
print(c.show2())  
print(c.show3())  


# QUE-4
class Animal:
    def sound(self):
        print("Animals make sound")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
class Cat(Animal):
    def meow(self):
        print("Cat meows")

d = Dog()
d.sound()
d.bark()

c = Cat()
c.sound()
c.meow()


# Que-5
class A:
    def show(self):
        print("Class A")
class B(A):
    def show(self):
        super().show()
        print("Class B")
class C(A):
    def show(self):
        super().show()
        print("Class c")

obj = C()
obj.show()


# QUE-6
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
s1 = Student("Priyal", 20)

num = 10
price = 99.99
text = "Python"
marks = [90, 85, 95]

print("Type of num:", type(num))
print("Type of price:", type(price))
print("Type of text:", type(text))
print("Type of marks:", type(marks))
print("Type of s1:", type(s1))


# QUE-7
class Student:
    def __init__(self):
        self.name = "Priyal"
    def display(self):
        print(self.name)

s = Student()
print(dir(s))


# QUE-8
class Student:
    pass
s = Student()
print(isinstance(s,Student))


# QUE-9
class Student:
    """This is Student class."""
    def display(self):
        """Display method"""
        print("Hello")

help(Student)