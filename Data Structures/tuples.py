#Tuples are ordered but immutable collection of elements( Can not be changed after creattion)
a=(3,2,22,8,5)
print(a)
print(a[2])
# a[3]=2 invalid as tuples are immutable
print(a)
b=(5)
print(type(b)) #This will be considered as integer not tuple

#----------------For creating single element tuple we just need to add a *(comma after the element)*  ------------------#
#-----------Otherwise it will be considered as normal datatype like integer, string etc.------------------#
c=(5,) #This is how we create a tuple with single element
print(type(c)) #This will be considered as tuple