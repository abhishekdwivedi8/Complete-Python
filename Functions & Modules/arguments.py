def add(a,b):#parameters 
    return a+b

c=add(5,3)#arguments
print(c)

# types of arguments 
# positional arguments 
# default arguments 
def add(a,b,plus=0):
    return a+b+plus

d=add(5,3)#if we pass the value then the value will be overriden 
print(d)
# keyword arguments 
e=add(b=5,a=3)
print(e)
