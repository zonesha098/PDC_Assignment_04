
import csv
import time
import argparse
from collections import defaultdict
from multiprocessing import Pool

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


def process_chunk(records):
    students = {}
    distribution = defaultdict(lambda: {g: 0 for g in GRADE_ORDER})

    for record in records:
        student_id = int(record["student_id"])
        class_id = int(record["class_id"])
        course = record["course_code"]
        credits = int(record["credit_hours"])
        marks = int(record["marks"])

        grade = get_grade(marks)
        points = GRADE_POINTS[grade]

        if student_id not in students:
            students[student_id] = {
                "class_id": class_id,
                "total_points": 0,
                "total_credits": 0
            }

        students[student_id]["total_points"] += points * credits
        students[student_id]["total_credits"] += credits

        distribution[course][grade] += 1

    return students, dict(distribution)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()

    workers = args.workers

    if workers not in [1, 2, 4, 8]:
        raise ValueError("Workers must be 1, 2, 4, or 8")

    # Load input before timing
    with open("input.csv", "r") as file:
        records = list(csv.DictReader(file))

    # Start timer before chunk creation and multiprocessing
    start_time = time.perf_counter()

    # Divide records by student ID
    total_students = max(int(r["student_id"]) for r in records)
    chunk_size = (total_students + workers - 1) // workers

    chunks = [[] for _ in range(workers)]

    for record in records:
        student_id = int(record["student_id"])
        chunk_index = min((student_id - 1) // chunk_size, workers - 1)
        chunks[chunk_index].append(record)

    # Process chunks using multiple processes
    with Pool(processes=workers) as pool:
        results = pool.map(process_chunk, chunks)

    # Combine worker results
    students = {}

    distribution = {
        f"C{i:02d}": {grade: 0 for grade in GRADE_ORDER}
        for i in range(1, 41)
    }

    for worker_students, worker_distribution in results:
        students.update(worker_students)

        for course, grades in worker_distribution.items():
            for grade, count in grades.items():
                distribution[course][grade] += count

    # Calculate GPA using half-up rounding
    gpa_results = []

    for student_id, data in students.items():
        numerator = data["total_points"]
        denominator = data["total_credits"]

        gpa_hundredths = (2 * numerator + denominator) // (2 * denominator)

        gpa = (
            f"{gpa_hundredths // 100}."
            f"{gpa_hundredths % 100:02d}"
        )

        gpa_results.append({
            "student_id": student_id,
            "class_id": data["class_id"],
            "gpa_hundredths": gpa_hundredths,
            "gpa": gpa
        })

    # Calculate class rankings
    class_groups = defaultdict(list)

    for student in gpa_results:
        class_groups[student["class_id"]].append(student)

    rank_results = []

    for class_id, group in class_groups.items():
        group.sort(
            key=lambda x: (-x["gpa_hundredths"], x["student_id"])
        )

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

    # Stop timer before writing output files
    end_time = time.perf_counter()
    processing_time = end_time - start_time

    # Write GPA file
    gpa_results.sort(key=lambda x: x["student_id"])

    with open("gpa.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["student_id", "gpa"])

        for student in gpa_results:
            writer.writerow([
                student["student_id"],
                student["gpa"]
            ])

    # Write ranks file
    rank_results.sort(
        key=lambda x: (x["class_id"], x["rank"], x["student_id"])
    )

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

    # Write grade distribution file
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

    print("Parallel processing completed!")
    print("Workers:", workers)
    print("Students processed:", len(students))
    print("Records processed:", len(records))
    print("Processing time:", round(processing_time, 4), "seconds")
    print("Output files: gpa.csv, ranks.csv, distribution.csv")


if __name__ == "__main__":
    main()
