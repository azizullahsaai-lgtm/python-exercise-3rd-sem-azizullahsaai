from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(self, name, email):
        self.name = name
        self.email = email

    @abstractmethod
    def role_info(self):
        pass

    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"


class Student(Person):

    def role_info(self):
        print("Role: Student")
        print(self)

    def __str__(self):
        return f"Student - {self.name} ({self.email})"


class Lecturer(Person):

    def role_info(self):
        print("Role: Lecturer")
        print(self)

    def __str__(self):
        return f"Lecturer - {self.name} ({self.email})"


class Course:

    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def __str__(self):
        return f"Course: {self.course_name}, Students: {len(self.students)}"


# Create objects
student1 = Student("Ali", "ali@gmail.com")
student2 = Student("Ahmad", "ahmad@gmail.com")
lecturer = Lecturer("Sara", "sara@gmail.com")


# Polymorphism: list of Person objects
people = [student1, student2, lecturer]

for person in people:
    person.role_info()
    print()


# Create Course
course = Course("Python Programming")

course.add_student(student1)
course.add_student(student2)

print(course)
