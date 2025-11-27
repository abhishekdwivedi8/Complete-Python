# Function scope and variable scope 
# variable scope only upto until a function can be hault
def sum(a,b):
    # a and b are local variables 
    c=a+b
    z=1 #It creates a local variable z which is destroyed after this function 
    return c

def greet():
    z=32 #Local variables
    print("Radhe Radhe")
z=8 # z is a global variable 
print(z)
print(sum(5,3))
print(z)


# Docstring

