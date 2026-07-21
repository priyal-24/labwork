# QUE-1
n = int(input("Enter array size: "))
arr = []
print("Enter array elements:")
for i in range(n):
    arr.append(int(input(f"a[{i}] = ")))
count = 0
for i in arr:
    count += 1
print("Length of an Array:", count)

# QUE-2
n = int(input("Enter array size: "))
arr = []
print("Enter array elements:")
for i in range(n):
    arr.append(int(input(f"a[{i}] = ")))
sum = 0
count = 0
for i in arr:
    sum += i
    count +=1
aver = sum / count
print(aver)

# QUE-3
n = int(input("Enter array size: "))
a = []
b = []
c = []
print("Enter array A's elements:")
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))
print("Enter array B's elements:")
for i in range(n):
    b.append(int(input(f"b[{i}] = ")))
for i in range(n):
    c.append(a[i] + b[i])
print("Array C is:", end=" ")
for i in c:
    print(i, end=" ")

# QUE-4
arr = []
for i in range(1, 11):
    arr.append(i)
print("Original Array:", arr)
print("After Multiplication by 2:")
for i in arr:
    print(i * 2, end=" ")

# QUE-5
arr = []
for i in range(1, 11):
    arr.append(i)
num = int(input("Enter a number: "))
found = False
for i in range(len(arr)):
    if arr[i] == num:
        print("Found at index:", i)
        found = True
        break
if not found:
    print("Not Found")

# QUE-6
n = int(input("Enter array size: "))
arr = []
print("Enter array elements:")
for i in range(n):
    arr.append(int(input(f"a[{i}] = ")))
print("Even Numbers:")
for i in arr:
    if i % 2 == 0:
        print(i, end=" ")
print()
print("Odd Numbers:")
for i in arr:
    if i % 2 != 0:
        print(i, end=" ")

# QUE-7
n = int(input("Enter array size: "))
arr = []
print("Enter array elements:")
for i in range(n):
    arr.append(int(input(f"a[{i}] = ")))
print("First Five Elements:")
for i in range(5):
    print(arr[i], end=" ")
print()
print("Alternate Elements:")
for i in range(0, n, 2):
    print(arr[i], end=" ")

# QUE-8
n = int(input("Enter array size: "))
arr = []
print("Enter array elements:")
for i in range(n):
    arr.append(int(input(f"a[{i}] = ")))
print("First Element:", arr[0])
print("Last Element:", arr[n - 1])
print("Middle Element:", arr[n // 2])