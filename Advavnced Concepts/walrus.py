# Walrus operator just an assignment operator 
# (:=)
# New addition in python 3.8
# It allows us to assign values to variables as part of a larger expression
def veryslowfunction():
    print("Something...")
    print("Something...")
    print("Something...")
    print("Something...")
    print("Something...")
    return 70

# a=veryslowfunction()
# if((a:=veryslowfunction())>10):
#     print(a)
# else:
#     print("Not greater than 10")

while((n:=input("Enter a number:"))):
    print(n)
    if(n=='q'):
        break