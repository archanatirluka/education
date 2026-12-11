



import csv
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(base_dir, "education_records.csv")

headers = ["student_id", "name", "grade", "course", "score"]

rows = [
    ["S101", "Aarav Sharma", "10th", "Mathematics", 92],
    ["S101", "Aarav Sharma", "10th", "Science", 88],
    ["S101", "Aarav Sharma", "10th", "English", 85],
    ["S102", "Diya Patel", "10th", "Mathematics", 95],
    ["S102", "Diya Patel", "10th", "Computer Science", 98],
    ["S103", "Rohan Verma", "11th", "Physics", 79],
    ["S103", "Rohan Verma", "11th", "Chemistry", 84],
    ["S103", "Rohan Verma", "11th", "Mathematics", ""],
    ["S104", "Ananya Reddy", "12th", "Economics", 91],
    ["S104", "Ananya Reddy", "12th", "Accountancy", 89],
]

with open(filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)

print(f"✅ Created at: {filename}")
