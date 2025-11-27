def sum(*args): # args collects all the arguments and creates a tuple
    print(args) # This prints a tuple 
    total = 0
    for i in args:
        total+=i
    return total

print(sum(342,2,7,9))