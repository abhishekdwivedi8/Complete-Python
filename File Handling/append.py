# Append adds data to the end of the file 
# Now adding more data in radhe.txt file
f=open("File Handling/radhe.txt","a")
string='''
Radha Rani lives in Barsana and Kanahiya lives in NandGaon and their favourite
Place is Vrindavan.'''
f.write(string)
f.close()