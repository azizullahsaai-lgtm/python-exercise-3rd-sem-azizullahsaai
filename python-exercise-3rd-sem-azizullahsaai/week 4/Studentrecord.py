from typing import Dict, Set, Any

# Dictionary: Student ID -> Student Record
students: Dict[int, Dict[str, Any]] = {
    101: {
        "name": "Ali",
        "courses": {"CS101", "MATH101", "ENG101"}
    },
    102: {
        "name": "Ahmad",
        "courses": {"CS101", "PHY101", "MATH101"}
    },
    103: {
        "name": "Sara",
        "courses": {"ENG101", "CS102"}
    }
}


# Add a course
def add_course(student_id: int, course_code: str) -> None:
    students[student_id]["courses"].add(course_code)


# Drop a course
def drop_course(student_id: int, course_code: str) -> None:
    students[student_id]["courses"].discard(course_code)


# Find common courses between two students
def common_courses(student_id1: int, student_id2: int) -> Set[str]:
    courses1: Set[str] = students[student_id1]["courses"]
    courses2: Set[str] = students[student_id2]["courses"]

    return courses1.intersection(courses2)


# Find all unique courses
def all_courses() -> Set[str]:
    result: Set[str] = set()

    for student in students.values():
        result = result.union(student["courses"])

    return result


# Add courses
add_course(101, "CS102")
add_course(102, "CS102")

# Duplicate course - set will not add it again
add_course(101, "CS101")

# Drop a course
drop_course(101, "ENG101")


# Display student records
for student_id, student in students.items():
    print("ID:", student_id)
    print("Name:", student["name"])
    print("Courses:", student["courses"])
    print()


# Common courses
print("Common courses between Ali and Ahmad:")
print(common_courses(101, 102))


# All unique courses
print("All unique courses:")
print(all_courses())
