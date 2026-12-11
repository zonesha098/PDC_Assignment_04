import csv
import random

REG_NO = 235142
N = 600000
STUDENTS = N // 5

random.seed(REG_NO)

records = []

for student_id in range(1, STUDENTS + 1):
    class_id = random.randint(1, 20)
    courses = random.sample(range(1, 41), 5)

    for course in courses:
        credit_hours = (course % 4) + 1
        marks = random.randint(0, 100)

        records.append([
            student_id,
            class_id,
            f"C{course:02d}",
            credit_hours,
            marks
        ])

random.shuffle(records)

with open("input.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "student_id",
        "class_id",
        "course_code",
        "credit_hours",
        "marks"
    ])
    writer.writerows(records)

print("Data generation completed!")
print("Total records:", len(records))
print("Total students:", STUDENTS)
print("Random seed:", REG_NO)
