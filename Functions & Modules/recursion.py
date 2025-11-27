#When a function call itself it is called recursion
# Fibonacci series 0 1 1 2 3 5 8 
'''
fib(0)=0
fib(1)=1
fib(2)=fib(0)+fib(1)
fib(3)=fib(2)+fib(1)
.
.
.
fib(n)=fib(n-2)+fib(n-1)

'''

def fib(n):
    # Base Case of recursion
    # Base case is necessary to avoid infinite iteration -> used in algorithms like fibonacci series and tree traversal
    if(n==0 or n==1):
        return n
    return fib(n-2)+fib(n-1)




result=fib(6)
print(result)








# def fib(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)
# for i in range(10):
#     print(fib(i),end=" ")
# print()
# def fact(n):
#     if n==0:
#         return 1
#     return n*fact(n-1)
# result=fact(5)
# print(result)