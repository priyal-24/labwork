# QUE-1
for i in range(1,21):
    if i%4==0:
        continue
    print(i)

# QUE-2
for i in range(1,11):
    if i==7:
        break
    print(i)

# QUE-3
word = "PYTHON"
for i in word:
    if i in"AEIOU":
        continue
    print(i)

# QUE-4
n = int(input("Enter the value of N : "))
for i in range(1, n + 1):
    print("\nMultiplication Table of", i)

for j in range(1,11):
    print(i, "*", j, "=", i*j)

# QUE-5
for i in range(1,6):
    for j in range(1, i+1):
        print(j, end="")
    print()

# QUE-6
for i in range(1,6):
    for j in range(5,5-i,-1):
        print(j, end="")
    print()

# QUE-7
for i in range(5,0,-1):
    for j in range(i,6):
        print(j, end="")
    print()

# QUE-8
for i in range(1,6):
    for j in range(i,6):
        print(j, end="")
    print()
