# ---------------------------Inheritance in Python---------------------------#
# Inheritance is a fundamental concept in Object-Oriented Programming (OOP) that allows a class (called the child or subclass) to inherit attributes and methods from another class (called the parent or superclass).
class Animal:
    location="Zoo"
    def __init__(self,name):
        self.name=name

    def speak(self):
        print("Generic animal Sound")

class Dog(Animal):# By doing so it will get all the attributes and methods of Animal class this is called inheritance
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

d=Dog("Buddy")
d.speak()
print(d.location) #Accessing inherited class attribute

#--------------Super() Function in Inheritance----------------#
# The super() function in Python is used to call a method from a parent class. It is commonly used in inheritance to access methods and attributes of the parent class from within a child class.
class Animal:
    location="Zoo"
    def __init__(self,name):
        self.name=name

    def speak(self):
        print("Speaking now...")

class Dog(Animal):# By doing so it will get all the attributes and methods of Animal class this is called inheritance
    def speak(self):        
        print("Woof!")
        super().speak() # Calling the speak method of the parent class by this we are able to use the functionality of parent class method in child class method

d=Dog("Buddy")
d.speak()