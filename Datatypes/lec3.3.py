# QUE-1

i = {1,2,3,4,5}
i.add(6)
print(i)

i.remove(3)
print(i)

print(2 in i)


# QUE-2

set_a = {1,2,3,4}
set_b = {3,4,5,6}

result = set_a.union(set_b)
print(result)

result = set_a.intersection(set_b)
print(result)

result = set_a.difference(set_b)
print(result)

 
# QUE-3

student = {"name":"Alice", "age":20, "grade":"A"}

print(student.items())

student["city"] = "Delhi"
print(student)

student.update({"age" : 21})
print(student)

student.pop("grade")
print(student)


# QUE-4

keys = ['id', 'name', 'email']
values = [101, 'Bob', 'bob@example.com']

student = dict(zip(keys, values))
print(student)


# QUE-5

A = '123'
a = str(int(A))
print(a)

B = [1,2,3]
b = tuple(list(B))
print(b)

C = (4,5,6)
c = list(tuple(C))
print(c)

D = [(1,'A'),(2,'B')]
d = dict(list(D))
print(d)


# QUE-6

fruits = ["apple", "banana", "mango", "grapes"]

del fruits[1]
print(fruits)

