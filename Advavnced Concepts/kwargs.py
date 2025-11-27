def marks(**kwargs):
    # kwargs stores values in the form of dictonay all the key value pairs which were passed to marks
    for i in kwargs.keys():
        print(f"The marks of {i} is {kwargs[i]}")

marks(radha=100,krishn=100,abhishek=8,sita=100,ram=100,hanuman=100)
