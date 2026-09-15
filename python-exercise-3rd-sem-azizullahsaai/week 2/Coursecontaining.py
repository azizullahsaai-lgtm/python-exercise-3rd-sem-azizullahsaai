from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(self, name, email):
        self.name = name
        self.email = email

    @abstractmethod
    def role_info(self):
        pass


class Student(Person):

    def role_info(self):
        print("Student:", self.name)
        print("Email:", self.email)


class Lecturer(Person):

    def role_info(self):
        print("Lecturer:", self.name)
        print("Email:", self.email)


class Course:

    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_students(self):
        print("Course:", self.course_name)
        print("Students:")

        for student in self.students:
            print("-", student.name)


# Create students
student1 = Student("Aziz", "ali@gmail.com")
student2 = Student("Mohammad", "ahmad@gmail.com")

# Create course
course = Course("Python Programming")

# Add students to course
course.add_student(student1)
course.add_student(student2)

# Display students
course.show_students()
