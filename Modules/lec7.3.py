# QUE-1
import uuid
print("Random UUID:", uuid.uuid4())  

namespace = uuid.NAMESPACE_DNS
print("Namespace UUID:", uuid.uuid3(namespace, "priyal.com"))

# QUE-2
import uuid
student = {
    101: uuid.uuid4(),
    102: uuid.uuid4(),
    103: uuid.uuid4()
}
for sid, uid in student.items():
    print(f"Student ID: {sid} -> UUID: {uid}")

# QUE-3
import uuid
uuid1 = uuid.uuid4()
uuid2 = uuid.uuid4()

print("UUID 1 ",uuid1)
print("UUID 2 ",uuid2)

if uuid1 == uuid2:
    print("Both UUIDs are equal")
else:
    print("Both UUIDs are different")

# QUE-4
import uuid
customer = input("Enter customer name: ")
order_id = uuid.uuid4()
print("\n Order Details")
print("Customer name: ", customer)
print("Order id: ", order_id)

# QUE-5
number = [45, 12, 78, 5, 33, 90]
print("Original list: ", number)
print("Ascending: ", sorted(number))
print("Descending: ", sorted(number, reverse=True))

# QUE-6
words = ["banana", "apple", "kiwi", "orange", "grapes"]
print("Original: ", words)
print("Sort by Length:")
print(sorted(words, key=len))
print("Sort by Last Letter:")
print(sorted(words, key=lambda x:x[-1]))

# QUE-7
students = [
    {"name": "Priyal", "age": 21},
    {"name": "keya", "age": 18},
    {"name": "Neha", "age": 22}
]
sorted_student = sorted(students, key=lambda x:x["age"])
print(sorted_student)

# QUE-8
name = ["priyal", "keya", "neha"]
upper_name = list(map(str.upper, name))
print(upper_name)

# QUE-9
number = [1,2,3,4,5]
squ = list(map(lambda x: x*x, number))
print(squ)

# QUE-10
prices = [100, 250, 500, 750]
final_price = list(map(lambda x: x + (x * 18 / 100), prices))
print(final_price)

# QUE-11
number = [10, 15, 22, 31, 40, 55, 60]
even = list(filter(lambda x: x % 2 == 0, number))
print(even)

# QUE-12
words = ["apple", "banana", "mango", "strawberry", "grapes"]
result = list(filter(lambda x: len(x) > 5, words))
print(result)

# QUE-13
scores = [35, 40, 65, 20, 80, 55]
result = list(filter(lambda x: x >= 40., scores))
print(result)

# QUE-14
from functools import reduce
numbers = [2, 3, 4, 5]
product = reduce(lambda x,y: x*y, numbers)
print(product)

# QUE-15
from functools import reduce
words = ["apple", "banana", "strawberry", "kiwi", "orange"]
result = reduce(lambda x,y: x if len(x) > len(y) else y, words)
print(result)

# QUE-16
from functools import reduce
words = ["Python", "is", "easy", "to", "learn"]
result = reduce(lambda x,y: x + " " + y, words)
print(result)