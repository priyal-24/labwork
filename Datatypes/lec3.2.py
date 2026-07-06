#QUE-1
fruits = ["apple","banana","watermalon","lychee","grapes"]
print(fruits[1])
print(fruits[4])

fruits.append("mango")
print(fruits)

fruits.pop(0)
print(fruits)

fruits.sort()
print(fruits)

fruits.sort(reverse=True)
print(fruits)


# QUE-2
num = (7,6,9,3,6)
print(num[2])

num[1]=2
print(num)
# tuple immutable hota hai, uske elements ko create hone ke baad change nahi kar sakta


# QUE-3
fruits_list = ["apple","banana","mango"]
fruits_tuple = ("apple","banana","mango")

fruits_list[0] = "orange"
print("list", fruits_list)

fruits_tuple[0] = "orange"
print("tuple", fruits_tuple)

# List is mutable. You can add, remove or modify elements after creating it.
# Tuple is immutable. Once created its elements cannot be changed.

# Raises a TypeError because python does not allow changing tuple elements after creation. Tuples are designed to store data that should remain fixed and unchanged.


# QUE-4

sqr = [x**2 for x in range(1,11)]
print(sqr)

even_num = [x for x in range(1,21) if x%2==0]
print(even_num)

word = ["hello","WORLD","PyThon"]
lowercase_word = [word.lower() for word in word]
print(lowercase_word)
