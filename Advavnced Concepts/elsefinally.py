try:
    a=365/10
except Exception as e:
    print(e)
# Gets executed when there is no error in a try block only if error then try will only execute 
else:
    print("Hey i am good")
