students = [
    {"id": 101, "name": "Ali", "score": 85},
    {"id": 102, "name": "Ahmad", "score": 72},
    {"id": 103, "name": "Sara", "score": 95},
    {"id": 104, "name": "Azada", "score": 65},
    {"id": 105, "name": "Sarwar", "score": 88}
]

# Sort students by score
sorted_students = sorted(students, key=lambda student: student["score"])

print("Students sorted by score:")

for student in sorted_students:
    print(student["id"], student["name"], student["score"])
