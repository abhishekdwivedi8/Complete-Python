#Class: Class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
#Object: Object is an instance of a class. It is created using the class blueprint and can have its own unique attributes and behaviors.
#Creating a class
class Employee:
    company="RadhaKrishn Inc" #Class Attribute
    #Constructor to initialize the object
    # def __init__(self, name, age, position):
    #     self.name = name
    #     self.age = age
    #     self.position = position

    # #Method to display employee details
    # def display_info(self):
    #     print(f"Name: {self.name}, Age: {self.age}, Position: {self.position}")
    #self refers to an object of a class which is being created 
    #It is mendatory to pass self as the first parameter to instance methods in a class.
    #Because when you call a method on an object, Python automatically passes the object itself as the first argument to the method.
    #for all the functions we are defining inside the class we have to pass self as first parameter
    def get_salary(self):# self is important here because self is a way to refer to the object of the class which is being created 
        print(self)
        return 50000




#Creating an object of the class
e=Employee()
#Accessing method of the object
print(e.get_salary())#Output: 50000
e2=Employee()
print(e2.get_salary())#Output: 50000
print(e2.company) #Accessing class attribute using object


