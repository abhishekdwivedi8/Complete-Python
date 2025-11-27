# Decorators with Arguments in Python
# Decorators can also accept arguments. To create a decorator that accepts arguments, we need to
# define a function that takes the arguments and returns a decorator function.
# This decorator function will then define the wrapper function that adds the desired functionality.
# def repeat(n):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             for _ in range(n):
#                 func(*args, **kwargs)
#         return wrapper
#     return decorator



def repeat(n):
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator

@repeat(8)
def sayhello(a):
    print(f"Radhe {a} Radhe")
'''
# When we call sayhello("Krishn"), it will print "Radhe Krishn Radhe" 8 times because the sayhello function is decorated with the repeat decorator with n=8.
 def decorator(func):
        def wrapper(a):
            for i in range(n):
                sayhello(a)
        return wrapper
'''

sayhello("Krishn")