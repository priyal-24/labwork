import pandas as pd
students = [
    {"id": 101, "name": "Alice", "score": 85},
    {"id": 102, "name": "Bob", "score": 78},
    {"id": 103, "name": "Charlie", "score": 92}
]
print("Student Names:")
for student in students:
    print(student["name"])

total = sum(student["score"] for student in students)
average = total / len(students)
print("\nAverage Score:", average)

students.append({"id": 104, "name": "David", "score": 88})
print("\nNew student added.")

for student in students:
    if student["id"] == 102:
        student["score"] = 88
        break
print("Score updated for ID 102.")

students = [student for student in students if student["name"] != "Charlie"]
print("Charlie record deleted.")

print("\nStudents scoring more than 80:")
for student in students:
    if student["score"] > 80:
        print(student["name"])

students.sort(key=lambda x: x["score"], reverse=True)
print("\nStudents Sorted by Score (Descending):")
for student in students:
    print(student)

highest = max(students, key=lambda x: x["score"])
print("\nHighest Scorer:")
print(highest)

print("\nStudent Report:")
grade_count = {"A": 0, "B": 0, "C": 0}
for student in students:
    score = student["score"]
    if score > 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    else:
        grade = "C"
    grade_count[grade] += 1
    print(f"Name: {student['name']} | Score: {score} | Grade: {grade}")


print("\nGrade Count:")
for grade, count in grade_count.items():
    print(f"{grade}: {count}")

df = pd.DataFrame(students)
print("\nDataFrame:")
print(df)

df.to_csv("students.csv", index=False)
print("\nData exported to students.csv")

df2 = pd.read_csv("students.csv")
print("\nRe-imported Data:")
print(df2)
print("\nScore Statistics:")
print("Mean :", df2["score"].mean())
print("Min  :", df2["score"].min())
print("Max  :", df2["score"].max())