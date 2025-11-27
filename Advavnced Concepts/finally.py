def divide(a,b):
    try:
        print(a/b)
        return
    except Exception as e:
        print(e)
        return None
    # This is always excecuted no matter if try completly executes or not  
    # if we use only print statement then the statement not executed becasue finally overrides return statement
    finally:
        print("This will always execute")
        print("Thank you for using the division program")


a=int(input("Enter a number 1 :"))
b=int(input("Enter a number 2 : "))
divide(a,b)