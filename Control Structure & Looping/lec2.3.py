# QUE-1
num = int(input("Enter a num: "))
while num != 0:
    num = int(input("Enter a num : "))
    print("program terminated.") 

# QUE -2
for i in range(1,11):
    print(i)
        
for i in range(1,11):
    print(i * i)

# QUE-3
num = 2
while num <=50:
    print(num)
    num +=2

# QUE-4
for i in range(1,21):
    print(i)

for i in range(1,21):
    if i%2!=0:
        print(i)

# QUE-5
for i in range(5,51,5):
    print(i)

# QUE-6
for i in range(10,0,-1):
    print(i)

# QUE-7
for i in range(1,51):
    if i%2==0 and i%3==0:
        print(i, "- Divisible by both")
    elif i%2==0:
        print(i, "- Divisible by 2")
    elif i%3==0:
        print(i, "- Divisible by 3")
    else:
        print(i, "- Not divisiable by 2 or 3")
            


