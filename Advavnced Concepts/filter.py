def isgreater(num):
    if num>5:
        return True
    else:
        return False

a=[1,3,5,234,34,32,6543,23,2,5,6,7,8]
# Because filter object is converted to a list using list() function
# filter function is used to create a new list or new filtered object for which we applied filter condition
new = list(filter(isgreater,a))
new =list(filter(lambda x: x>5, a))
print(new)
