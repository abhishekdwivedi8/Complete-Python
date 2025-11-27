# Getter and Setter in Python
# To make an attribute read-only, define just the @property decorator(the getter) and leave out the @name.setter method. Trying to set a value to that attribute will raise an AttributeError.
#Same as getters and setters in java

class Employee:
    def __init__(self,name, salary):
        self.name=name
        self.salary=salary
    @property
    def first_name(self):
        l=self.name.split(" ")
        return l[0]

    @first_name.setter
    def first_name(self,first):
        l=self.name.split(" ")
        new_name=f"{first} {l[1]}"
        self.name=new_name


e=Employee("Radhe Shyam",8)
    # print(e.first_name)
    # e.set_first_name("Shyam")
    # print(e.name)
print(e.first_name)
e.first_name="Radha"
print(e.name)


    