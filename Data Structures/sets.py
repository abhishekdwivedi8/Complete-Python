# Sets are unordered collections of unique elements
# Sets are mutable, meaning we can add or remove elements after creation
# Sets do not allow duplicate elements(No Duplicate Elements are allowed)
s={5,3,8,2,1,3,5} # Duplicate 3 and 5 will be ignored
print(s,type(s)) # Output: {1, 2, 3, 5, 8} <class 'set'>


#print(s[3]) # This will throw an error as sets are unordered and do not support indexing


#---------------------Sets Methods---------------------#
s.add(10) # Adds an element to the set
print(s)
s.remove(2) # Removes an element from the set; raises KeyError if not found
print(s)
s.discard(4) # Removes an element from the set; does not raise an error if not found
print(s)
s.pop() # Removes and returns an arbitrary element from the set
print(s)
s.clear() # Removes all elements from the set
print(s)
# You can also create a set using the set() constructor
t=set([1,2,3,4,5,5,4]) # Duplicate
print(t) # Output: {1, 2, 3, 4, 5}
# Set operations
a={1,2,3,4}
b={3,4,5,6}
print(a.union(b)) # Union of sets
print(a.intersection(b)) # Intersection of sets
print(a.difference(b)) # Difference of sets
print(b.difference(a)) # Difference of sets
print(a.symmetric_difference(b)) # Symmetric difference of sets
print(a.issubset(b)) # Check if a is subset of b
print(a.issuperset(b)) # Check if a is superset of b
print(a.isdisjoint(b)) # Check if a and b have no elements in common
# Frozenset: Immutable version of a set
f=frozenset([1,2,3,4,5])
print(f) # Output: frozenset({1, 2, 3, 4, 5})