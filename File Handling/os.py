import os
a=os.listdir("Data Structures")
print(a)
print(os.getcwd())
print(os.path.exists("radhe.txt"))
os.remove("File Handling\sample.txt")
# os.rmdir("dir")  --> Since it will only delete empty directories only 