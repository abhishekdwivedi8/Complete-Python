# # Exceptioon Handling

# while(True):
#     # Try and except statements are used to handle errors in python
#     try:
#         a=int(input("Enter a number : "))
#         b=int(input("Enter another number : "))
#         print(f"The sum is : {a/b}")
#     except ValueError:
#         print("Invalid input! Please enter numeric values only. Please don't perform bad typecasts")
#     except ZeroDivisionError:
#         print("You can't divide by zero!")  
#     except Exception as e:
#         print("Some error occurred!", e)
#         # print(f"Error Details: {e}")



a=int(input("Enter a number 1 :"))
b=int(input("Enter a number 2 : "))
if b==0:
    raise ValueError("Please don't divide by zero")
print(f"The division of values is : {a/b}")
