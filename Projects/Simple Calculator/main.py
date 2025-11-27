try:
    a=int(input("Enter a 1st number : "))
    b=int(input("Enter a 2nd number : "))
    print("What kind of operation you want to perform.\nPress + for addition\nPress - for substraction\nPress * for multiplication\nPress / for division")
    o=input("Enter operation : ")
    match o:
        case "+":
            print("Addition of two numbers is : ",a+b)
        case "-":
            print("Substraction of two numbers is : ",a-b)
        case "*":
            print("Multiplication of two numbers is : ",a*b)
        case "/":
            print("Division of two numbers is : ",a/b)
        case _:# Default case -> case default:
            print("Enter a valid operation")
    
except Exception as e:
    print("Enter a valid 1st and  2nd value")

