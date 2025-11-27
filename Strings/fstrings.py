#String formatting using f-strings in Python
template="Dear {}, You are awesome!. Take this {}$ bag of money."
a="Anand"
b=100
s=template.format(a,b)
print(template.format(a,b))#Traditional way using format method
print(f"Dear {a}, you are awesome!. Take this {b}$ bag of money.")#Convenient way using f-strings



print(ord('a')) #gives ascii value of character
print(chr(97)) #gives character of ascii value