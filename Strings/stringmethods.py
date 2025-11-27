name="Kanpur" #Strings are immutable in python
# name[0]="k" # This will give error as strings are immutable

# a=len(name)
# print(a)
# print(name.upper(),name )
# print(name.lower(),name )
# print(name.capitalize(),name )
# print(name.title(),name )
# print(name.strip(),name )
# print(name.lstrip(),name )
# print(name.rstrip(), name )
# print(name.find("p"), name )
# print(name.replace("Kan", "Kanha"), name )

# list="Rampur,Kanhapur,Mathura,Vrindavan,Gokul,Barsana"
# print(list.split(","))
# #converting list back to string
# newstr=",".join(["Rampur","Kanhapur","Mathura","Vrindavan","Gokul","Barsana"])
# print(newstr)


text="Python123"
print(text.isalnum()) #True if all characters are alphanumeric
print(text.isalpha()) #True if all characters are alphabetic
print(text.isdigit()) #True if all characters are digits
print(text.islower()) #True if all characters are lowercase
print(text.isupper()) #True if all characters are uppercase
print(text.isspace()) #True if all characters are whitespace characters

# print(name.upper())
# print(name.lower())
# print(name.title())
# print(name.capitalize())
# print(name.swapcase())
# print(name.strip())
# print(name.replace("K", "X"))
# print(name.split("a"))
# print(name.join(["Hello", "World"]))
# print(name.find("p"))