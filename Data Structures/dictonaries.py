#--------------------------Dictionaries store key-value pairs and allow fast lookups based on keys------------------#
#--------------------------Dictionaries are mutable, meaning we can add, remove, or change key-value pairs------------------#
#--------------------------Dictionaries are unordered collections of items------------------#
#--------------------------Dictionaries can store multiple data types as values------------------#
marks={"Radha":95,"Krishn":88,"Sita":95,"Ram":85,"Rishu":90} #Creating a dictionary with five key-value pairs
print(marks,type(marks)) #Printing the dictionary and its type


#---------------Strings are hashable, integers are hashable, tuples are hashable, but lists are not hashable----------------#
#--------------------------Dictionaries are hashable, meaning they can be used as keys in other dictionaries or as elements in sets------------------#
'''info={
    "name":"Radha",
    "age":19,
    "eligible":True,
    "marks":95
}'''

#--------------Make sure the key you are using is hashable------------------#
# because python uses a technique called hashing to quickly look up values based on their keys.
marks["Radha"]=100 #Updating value of existing key
print(marks.keys()) #Printing all keys in the dictionary
print(marks.values()) #Printing all values in the dictionary
print(marks.items()) #Printing all key-value pairs in the dictionary
print(marks.pop("Rishu")) #Removing a key-value pair from the dictionary using pop() method
print(marks)
marks.clear() #Clearing all key-value pairs from the dictionary
print(marks)