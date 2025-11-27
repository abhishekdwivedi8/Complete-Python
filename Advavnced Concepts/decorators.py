#Decorators in python
# Decorators is a function that takes another function as an argument, It creates a wrapper function inside its body that adds some functionality before and after the execution of the original function.
# This decorated function is then returned and can be used in place of the original function.
# Decorator is a function that takes a function, It creates a new function inside its body (wrapper). Then it returns that new function
# This method is a an example of nested functions in python
#-------------------------------Approach 1---------------------------------#
def decorators(func):
    def wrapper():
        print("Before executing the function")
        func()
        print("After executing the function")
    return wrapper
def sayhello():
    print("Hello")

# sayhello()
f=decorators(sayhello)
f()

'''f will look something like this 
Sayhello function is decorated and look like that
def f():
print("Before executing the function")
print("Hello")
print("After executing the function")
'''



#-----------------------------------Approach 2---------------------------------#
def decorators(func):   
    def wrapper():
        print("Before executing the function")
        func()
        print("After executing the function")
    return wrapper  
@decorators #This line is equivalent to sayhello=decorators(sayhello)
def sayhello():
    print("Hello")

sayhello()  #Now when we call sayhello it will call the wrapper function inside decorators function