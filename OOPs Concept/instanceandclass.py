#Defining a class named Employee


class Employee:
    company="RadhaKrishn Inc" #Class Attribute
    #Constructor to initialize the object
    def __init__(self, name, age, position,company):
        self.name = name # Creates an instance attribute 'name' and assigns the value passed during object creation
        self.age = age # Creates an instance attribute 'age' and assigns the value passed during object creation
        self.position = position # Creates an instance attribute 'position' and assigns the value passed during object creation
        self.company=company

    #Method to display employee details
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Position: {self.position}")
    #self refers to an object of a class which is being created 
    #It is mendatory to pass self as the first parameter to instance methods in a class.
    #Because when you call a method on an object, Python automatically passes the object itself as the first argument to the method.
    #for all the functions we are defining inside the class we have to pass self as first parameter
    def get_salary(self):# self is important here because self is a way to refer to the object of the class which is being created 
        print(self)
        return 50000

e1=Employee("Radha",25,"Developer","RadhaKrishn Inc") #Creating an object of the class with name, age and position
e2=Employee("Krishn",28,"Manager","ShyamaJu Inc") #Creating another object of the class with different name, age and position
e1.display_info() #Accessing method of the object to display employee details
e2.display_info() #Accessing method of the object to display employee details
print(e1.company) #Accessing instance attribute using object
print(e2.company) #Accessing instance attribute using object

print(Employee.company) #Accessing class attribute using class name

#     Object Introspection
print(dir(e2))