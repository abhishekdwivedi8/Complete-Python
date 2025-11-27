# A new and better approach to work with files 
# f=open("File Handling/radhe.txt","r")
# content=f.read()
# print(content)
# f.close()

# --------------------- A Better Approach --------------------- #
with open("File Handling/radhe.txt", "r") as f:# Context Manager
    content=f.read()
    print(content)
    # No need to write f.close() because file is automatically closed by default when using with syntax

