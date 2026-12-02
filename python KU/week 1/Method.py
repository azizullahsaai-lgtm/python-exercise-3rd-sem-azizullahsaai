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
        print("Role: Student")
        print("Name:", self.name)
        print("Email:", self.email)


class Lecturer(Person):

    def role_info(self):
        print("Role: Lecturer")
        print("Name:", self.name)
        print("Email:", self.email)


# Create objects
student = Student("Ali", "ali@gmail.com")
lecturer = Lecturer("Ahmad", "ahmad@gmail.com")

# Call overridden methods
student.role_info()
print()

lecturer.role_info()
