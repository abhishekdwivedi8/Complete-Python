# Used for pattern matching in strings
# For Going deeper in regular expression site -> https://regexr.com/
import re
text="Radhe Radhe Shyama Pyari Kunj Bihari"
#Search for the pattern "Radhe" in the text
# It returns the first occurence of the pattern in the string

# match=re.search("Radhe", text) 
# match=re.search("Shyama",text)
# print(match)
# if match:
#     print("Match found!")
#     print("Start index: ",match.start())
#     print("End index: ",match.end())

# For finding all occurances of the pattern in the string
matches=re.findall("Radhe", text, re.IGNORECASE)# Case-insensitive search
print("Matches : ",matches)

#Modification  in text
new_text=re.sub("Shyama", "Shyama Pyari", text)# Replace all occurances of "Radhe" with "Radha"
print(" New Text : ",new_text)
