# Static , Class and Intance Methods in Python
# In Python, methods inside a class can be categorized into three types: instance methods, class methods, and static methods.
# Each type serves a different purpose and has different behaviors.
class Employee:
    company="Google"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def showdetails(self):  #Instance Method
        print(f"The employee name is {self.name} and salary is {self.salary} working in {self.company}")

    @classmethod   #Class Method
    def changecompany(cls,newcompany):
        cls.company=newcompany

    @staticmethod   #Static Method
    def greet():
      print("Good Morning, Have a nice day!")
    # Instance method(default method)
    def print_info(self):
        info=f"The name is {self.name} and salary is {self.salary}"
        print(info)

    # Static method can also be called using class name
    @staticmethod # A static method is a method that does not require to declare self or cls parameter.
    def sum(a,b):
        return a+b
    
    # Class method can also be called using object
    @classmethod
    def print_company(cls):
        print(cls.company)

    # Change class variable using object
    @classmethod
    def change_company(cls,new_company):
        cls.company=new_company

e1=Employee("Radhe",8)
# e.showdetails() #Instance method called using object
# Employee.changecompany("Youtube") #Class method called using class name
# e.showdetails()
e2=Employee("Shyam",10)
print(Employee.company)
e1.print_info()
e2.print_info()
e1.print_company()
e1.change_company("Meta")
e1.print_company()
print(Employee.company)
# print(Employee.name)  #This will give error because name is instance variable