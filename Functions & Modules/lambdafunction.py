#anonymous function --> Lambda Function
#syntax --> lambda arguments : expression
# One liner function is needed when we want to write a single very compact function and pass function to a
# function we use lambda function 

square=lambda x:x*x
'''
As Good as writing
def square(a):
return a*a

'''

sum=lambda x,y:x+y
''' 
As Good as writing
def sum(x,y):
return x+y

'''
x = lambda a : a + 10
print(x(5))

x = lambda a,b : a*b
print(x(5,6))

x = lambda a,b,c : a+b+c
print(x(5,6,2))

def myfunc(n):
    return lambda a : a * n

mydoubler = myfunc(2)
print(mydoubler(11))

mytripler = myfunc(3)
print(mytripler(11))
