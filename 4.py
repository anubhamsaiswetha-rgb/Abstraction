from abc import ABC, abstractmethod
class Employee:
    @abstractmethod
    def salary(self):
        pass
class Developer(Employee):
    def salary(self):
        print("the salary is 50000")
class Manager(Employee):
    def salary(self):
        print("salary is of 90000")
e= Employee()
d=Developer()
m=Manager()


d.salary()
m.salary()

