# We have to modify the global variable in method but we have to use keyword -> global
#Excessive use of global variable makes debugging harder

def sum(a,b):
    print("Hey i am summing two variables")
    c=a+b
    # Using keyword -> global will refer to variable which is globally present 
    global z # Please modify global z this indicate 
    z=0 #This will refer to global z and not create a local variable 
    return c

z=3
print(sum(5,3))
print(z)