# Dunder methods are the form of double underscore methods in Python that allow you to define the behavior of your objects for built-in operations.
# Here are some examples of magic dunder methods:
class Employee:
    # __init__ is a magic method that initializes a new object
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def __str__(self):
        return f"The name is {self.name} and the salary is {self.salary}"
    # Double underscore methods are also called magic methods
    def __repr__(self):
        return f"Employee Name: '{self.name}'\nSalary: {self.salary}"
    # Dunder stands for *Double underscore* methods
    def __len__(self):
        return len(self.name)

e=Employee("Abhishek", 888888)
print(e.name,e.salary)
print(str(e))
print(repr(e))
print(len(e))