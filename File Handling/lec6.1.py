# QUE-1
file = open("sample.txt", "w")
file.write("Python is a versatile programming language.")
file.close()
print("Data written successfully.")


# QUE-2
file = open("sample.txt", "r")
print(file.read())
file.close()

file = open("sample.txt", "w")
file.write("Learning file handling in python is fun!")
file.close()
print("File updated successfully.")


# QUE-3
file = open("sample.txt", "r")
for line in file:
    print(line, end="")
file.close()


# QUE-4
file = open("sample.txt", "w")
file.write("Python is easy to learn.\n")
file.write("It has numerous libraries.\n")
file.write("File handling is one of its features.\n")
file.close()
print("Lines written successfully.")


# QUE-5
file = open("notes.txt","a")
file.write("Line 4: Python supports multiple modes of file handling.\n")
file.close()
print("Lines appended successfully.")


# QUE-6
file = open("sample.txt","rb")
data = file.read()
print(data)
file.close()


# QUE-7
file = open("sample.txt", "r")
text = file.read()
characters = len(text)
words = len(text.split())
lines = len(text.splitlines())
print("Characters : ", characters)
print("Words : ", words)
print("Lines : ", lines)
file.close()


# QUE-8
file = open("sample.txt", "r+")
print("Existing Content: ")
print(file.read())
file.write("\nThis file was last modified by adding this sentence.")
file.seek(0)
print("\nUpdated Content:")
print(file.read())
file.close()


# QUE-9
word = input("Enter word to search: ")
file = open("sample.txt", "r")
line_no = 1
for line in file:
    if word in line:
        print("Word found at line:", line_no)
    line_no += 1
file.close()


# QUE-10
source = open("source.txt","r")
data = source.read ()
backup = open("backup.txt","w")
source.close()
backup.close()
print("File copied successfully.")


# QUE-11
f = open("source.txt","r")
print("r mode:")
print(f.read())
f.close()

f = open("source.txt","w")
f.write("This is w mode.")
f.close()

f = open("source.txt","a")
f.write("\nThis is a mode.")
f.close()

f = open("source.txt","r+")
print("\nr+ mode:")
print(f.read())
f.write("\nAdded using r+")
f.close()

f = open("source.txt","w+")
f.write("This is w+ mode.")
f.seek(0)
print("\nw+ mode:")
print(f.read())
f.close()

f = open("source.txt","a+")
f.write("\nAdded using a+")
f.seek(0)
print("\na+ mode:")
print(f.read())
f.close()