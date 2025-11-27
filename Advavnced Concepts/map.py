# they are higher order functions
# Map by default returns a map object
# in order to convert it into a list we have to use list() function
numbers=[1,2,3,4,5,6,7,8,9,10]
def square(x):
    return x*x

# new = list(map(square,numbers))
new = list(map(lambda x: x*x, numbers))
print(new)