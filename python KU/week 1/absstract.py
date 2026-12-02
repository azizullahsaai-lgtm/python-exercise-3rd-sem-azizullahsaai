from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email


    # from abc import ABC, abstractmethod
    # class Person(ABC):
    # def __init__(self, name, email):
    #   self.name = name
    #   self.name = email

    @abstractmethod
    def job(self):
        pass


class Employee(Person):
    def job(self):
        print("Employee is working")


employee = Employee("Sara", "sara@gmail.com")

print("Name:", employee.name)
print("Email:", employee.email)
employee.job()





