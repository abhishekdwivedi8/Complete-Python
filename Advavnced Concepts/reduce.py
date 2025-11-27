# Reduce basically reduces a given iterable to a single cumulative value by applying a binary function cumulatively to the items of the iterable.
from functools import reduce
a= [1,2,3,4,5,6]
#  [3,3,4,5,6]
#  [6,4,5,6]
#  [10,5,6]
#  [15,6]
#  [21]
def add(x,y):
    return x+y
# The reduce function applies the add function cumulatively to the items of the iterable
# Reduce takes two arguments, a function and an iterable
result = reduce(add,a)
print(result)