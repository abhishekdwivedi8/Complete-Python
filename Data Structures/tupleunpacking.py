# --------------- Tuples are like list that don't have a lot of operations because they are immutable ----------------#
# --------------- They are used to group related data together ----------------#
# --------------- They use less memory than lists ----------------#
# --------------- They are faster than lists ----------------#
# --------------- They can be used as (keys in dictionaries) ----------------#
# --------------- They can be used to return multiple values from a function ----------------#
# --------------- They can be unpacked into multiple variables ----------------#
# --------------- They can be nested ----------------#
# --------------- They can be concatenated ----------------#
# --------------- They can be sliced ----------------#
#----------------Safe for unintended data modification--------------------#
#----------------Common tuples methods are:------------------------------------#
#  count() -> returns the number of occurrences of a value such count of particular element in the tuple
# index() -> returns the index of the first occurrence of a value(element) in the tuple
tu=(3,8,45)
a,b,c=tu
print(a,b,c)
