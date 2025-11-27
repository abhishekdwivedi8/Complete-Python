#Create a list containing the table of 5


#--------------------Shortcut for entire for loop in one line------------------------------------#
# a=5
# table=[]
# for i in range(1,11):
#     table.append(a*i)


#-----------------------------------One line list comprehension----------------------------------#
table=[5*i for i in range(1,11)]
print(table)