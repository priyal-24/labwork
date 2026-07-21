# QUE-1
matrix = []
print("Enter 3x3 matrix elements:")
for i in range(3):
    row = []
    for j in range(3):
        row.append(int(input(f"Element [{i}][{j}] = ")))
    matrix.append(row)
print("\nMatrix is:")
for row in matrix:
    for element in row:
        print(element, end="\t")
    print()

# QUE-2
matrix = []
print("Enter elements of 2x3 matrix:")
for i in range(2):
    row = []
    for j in range(3):
        row.append(int(input(f"Element [{i}][{j}] = ")))
    matrix.append(row)
print("\nTranspose Matrix:")
for j in range(3):
    for i in range(2):
        print(matrix[i][j], end="\t")
    print()

# QUE-3
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = []
total = 0
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Element [{i}][{j}] = "))
        row.append(value)
        total += value
    matrix.append(row)
print("Sum of all elements =", total)

# QUE-4
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))
matrix = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input(f"Element [{i}][{j}] = ")))
    matrix.append(row)
maximum = matrix[0][0]
minimum = matrix[0][0]
for row in matrix:
    for element in row:
        if element > maximum:
            maximum = element
        if element < minimum:
            minimum = element
print("Maximum =", maximum)
print("Minimum =", minimum)

# QUE-5
numbers = [45, 12, 89, 5, 30, 18]
print("Original List:", numbers)
numbers.sort()
print("Sorted List:", numbers)

# QUE-6
students = [("Ram", 85), ("Shyam", 72), ("Amit", 90), ("Priya", 80)]
print("Original List:")
print(students)
sorted_list = sorted(students, key=lambda x: x[1])
print("Sorted List:")
print(sorted_list)

# QUE-7
students = [
    {"Name": "Ram", "Marks": 85},
    {"Name": "Shyam", "Marks": 72},
    {"Name": "Amit", "Marks": 90},
    {"Name": "Priya", "Marks": 80}
]
print("Original List:")
print(students)
sorted_students = sorted(students, key=lambda x: x["Marks"])
print("Sorted List:")
print(sorted_students)

# QUE-8
numbers = [45, 12, 89, 5, 30]
print("Original List:", numbers)
numbers.sort()
print("After sort():", numbers)
numbers2 = [45, 12, 89, 5, 30]
new_list = sorted(numbers2)
print("Original List after sorted():", numbers2)
print("New Sorted List:", new_list)

