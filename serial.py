
import csv
import time

GRADE_POINTS = {
    "A": 400,
    "A-": 367,
    "B+": 333,
    "B": 300,
    "B-": 267,
    "C+": 233,
    "C": 200,
    "C-": 167,
    "F": 0
}

GRADE_ORDER = ["A", "A-", "B+", "B", "B-", "C+", "C", "C-", "F"]


def get_grade(marks):
    if marks >= 85:
        return "A"
    elif marks >= 80:
        return "A-"
    elif marks >= 75:
        return "B+"
    elif marks >= 70:
        return "B"
    elif marks >= 65:
        return "B-"
    elif marks >= 60:
        return "C+"
    elif marks >= 55:
        return "C"
    elif marks >= 50:
        return "C-"
    else:
        return "F"


# Load input before starting the timer
with open("input.csv", "r") as file:
    records = list(csv.DictReader(file))


# Start timing the processing work
start_time = time.perf_counter()

students = {}
distribution = {}

for course_number in range(1, 41):
    course = f"C{course_number:02d}"
    distribution[course] = {grade: 0 for grade in GRADE_ORDER}


for record in records:
    student_id = int(record["student_id"])
    class_id = int(record["class_id"])
    course = record["course_code"]
    credit_hours = int(record["credit_hours"])
    marks = int(record["marks"])

    grade = get_grade(marks)
    points = GRADE_POINTS[grade]

    if student_id not in students:
        students[student_id] = {
            "class_id": class_id,
            "total_points": 0,
            "total_credits": 0
        }

    students[student_id]["total_points"] += points * credit_hours
    students[student_id]["total_credits"] += credit_hours

    distribution[course][grade] += 1


# Calculate GPA using half-up rounding
gpa_results = []

for student_id, data in students.items():
    numerator = data["total_points"]
    denominator = data["total_credits"]

    gpa_hundredths = (2 * numerator + denominator) // (2 * denominator)

    gpa = f"{gpa_hundredths // 100}.{gpa_hundredths % 100:02d}"

    gpa_results.append({
        "student_id": student_id,
        "class_id": data["class_id"],
        "gpa_hundredths": gpa_hundredths,
        "gpa": gpa
    })


# Calculate class ranks
class_groups = {}

for student in gpa_results:
    class_id = student["class_id"]
    class_groups.setdefault(class_id, []).append(student)

rank_results = []

for class_id, group in class_groups.items():
    group.sort(key=lambda x: (-x["gpa_hundredths"], x["student_id"]))

    previous_gpa = None
    current_rank = 0

    for position, student in enumerate(group, start=1):
        if student["gpa_hundredths"] != previous_gpa:
            current_rank = position
            previous_gpa = student["gpa_hundredths"]

        rank_results.append({
            "class_id": class_id,
            "rank": current_rank,
            "student_id": student["student_id"],
            "gpa": student["gpa"]
        })


# Stop timing before writing output files
end_time = time.perf_counter()
processing_time = end_time - start_time


# Write GPA output
gpa_results.sort(key=lambda x: x["student_id"])

with open("gpa.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["student_id", "gpa"])

    for student in gpa_results:
        writer.writerow([student["student_id"], student["gpa"]])


# Write rank output
rank_results.sort(key=lambda x: (x["class_id"], x["rank"], x["student_id"]))

with open("ranks.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["class_id", "rank", "student_id", "gpa"])

    for student in rank_results:
        writer.writerow([
            student["class_id"],
            student["rank"],
            student["student_id"],
            student["gpa"]
        ])


# Write grade distribution output
with open("distribution.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["course_code", "grade", "count"])

    for course in sorted(distribution):
        for grade in GRADE_ORDER:
            writer.writerow([
                course,
                grade,
                distribution[course][grade]
            ])


print("Serial processing completed!")
print("Students processed:", len(students))
print("Records processed:", len(records))
print("Processing time:", round(processing_time, 4), "seconds")
print("Output files: gpa.csv, ranks.csv, distribution.csv")
