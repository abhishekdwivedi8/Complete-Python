# modes in file 
# rb, rt -> since t is by default placed thus there is no need to write t along with r

f = open("File Handling/harry.txt","r")
content = f.read()
print(content)
f.close()