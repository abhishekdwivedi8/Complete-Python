name ="kanpur"
print(name[0:2]) # goes from index 0 to 2-1
print(name[2:-1]) #same as name[2:6]
print(name[0:6:1]) #name[start:end:step]   <--- This will print the entire string
# print(name[0:6:n])# Skips n-1 characters after printing a character
print(name[0:5:2]) #skips 1 character after printing a character
print(name[:5]) #if star index is not given it is considered as 0
print(name[0:]) #if end index is not given it is considered as length of string
print(name[:]) #prints the entire string
print(name[::2]) #prints the entire string skipping 1 character after printing a character
print(name[::-1]) #reverses the string
