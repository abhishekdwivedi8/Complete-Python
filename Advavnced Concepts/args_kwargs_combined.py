# Special case for combining args and kwargs together and use them as 
# But a condition is that we first use args then use kwargs 
#Only condition is that we have to write args first then kwargs
def my_func(*args,**kwargs):
    print(args)
    print(kwargs)

my_func(10,20,30,40,50,60,70,Radha=8,Krishn=8)