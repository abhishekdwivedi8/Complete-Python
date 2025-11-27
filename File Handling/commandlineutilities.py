# Creating our own command line utility using -> argparse
import argparse
import sys

# def calc(args):
#     if args.o == 'add':
#         return args.x + args.y
#     elif args.o == 'sub':
#         return args.x - args.y
#     elif args.o == 'mul':
#         return args.x * args.y
#     elif args.o == 'div':
#         return args.x / args.y
#     else:
#         return "Something went wrong"

# if __name__ == '__main__':
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--x', type=float, default=1.0, help="Enter first number. This is a utility for calculation. Please contact harry bhai")
#     parser.add_argument('--y', type=float, default=3.0, help="Enter second number. This is a utility for calculation. Please contact harry bhai")
#     parser.add_argument('--o', type=str, default="add", help="This is a utility for calculation. Please contact harry bhai")

#     args = parser.parse_args()
#     sys.stdout.write(str(calc(args)))


parser=argparse.ArgumentParser(description="Simple Calculator")
parser.add_argument("num1",type=float,help="First Number")
parser.add_argument("num2",type=float,help="Second Number")
parser.add_argument("operation",choices=["add","sub","div","mul"],help="Operation to perform")
args=parser.parse_args()
print(args)
if(args.operation=="add"):
    print(f"The result is {args.num1+args.num2}")
elif(args.operation=="sub"):
    print(f"The result is {args.num1-args.num2}")
elif(args.operation=="mul"):
    print(f"The result is {args.num1*args.num2}")
elif(args.operation=="div"):
    print(f"The result is {args.num1/args.num2}")
else:
    print("Invalid Operation")


# if __name__ == '__main__':
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--x', type=float, default=1.0, help="Enter first number. This is a utility for calculation. Please contact harry bhai")
#     parser.add_argument('--y', type=float, default=3.0, help="Enter second number. This is a utility for calculation. Please contact harry bhai")
#     parser.add_argument('--o', type=str, default="add", help="This is a utility for calculation. Please contact harry bhai")

#     args = parser.parse_args()
#     sys.stdout.write(str(calc(args)))
