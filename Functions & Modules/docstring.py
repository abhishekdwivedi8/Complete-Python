# Use of docstring help to tell about the functionality of function  this will helps us to attach some information to a function this method is 
# Very important because it tell what function is and what it does and information about their variables
def sum(a,b):
    # """This function takes two variables and returns their sum"""
    '''This return sum of two variables'''
    return a+b

print(sum.__doc__)

#Proper format docstring function
def add(a,b):
    """
    This function takes two variables and returns their sum.

    Args:
        a (int or float): The first variable.
        b (int or float): The second variable.

    Returns:
        int or float: The sum of the two variables.
    """
    return a + b

print(add.__doc__)