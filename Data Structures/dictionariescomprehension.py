#-------- Dictionary Comprehension --------#
# Creating a dictionary using dictionary comprehension

table={i:5*i for i in range(1,11)}
print(table)

#---------------When to use which data structure?----------------#
# Lists: When you need an ordered collection of items that may contain duplicates and you need to access elements by their position.
# Tuples: When you need an ordered collection of items that should not be changed (immutable) and you need to access elements by their position.
# Sets: When you need an unordered collection of unique items and you need to perform fast membership testing.
# Dictionaries: When you need a collection of key-value pairs and you need to access values by their keys.


# Data Structure              features                           Best for
# Lists               Ordered, mutable, allows duplicates        Ordered collection of items,storing sequence of elements, dynamic data
# Tuples              Ordered, immutable, allows duplicates      Fixed collection of items,storing sequence of elements, data integrity,dictionary keys
# Sets                Unordered, mutable, no duplicates,unique          Unique items, membership testing, mathematical set operations, removing duplicates from a collection, set operations
# Dictionaries        Unordered, mutable, key-value pairs       Key-value pairs, fast lookups based on keys, JSON-like data representation,structurd data storage