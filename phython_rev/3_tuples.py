print("tuples #################################################################")

tuple1 = (1, 2, 3, 4, 5)
print(tuple1)
print(tuple1[0])
print(tuple1[-1]) # last element
print(tuple1[1:4]) # elements from index 1 to 3
print(tuple1[::2]) # every second element
print(tuple1[::-1]) # reversed tuple
print(tuple1[1:]) # elements from index 1 to end

tuple2 = ((1, 2), (3, 4), (5, 6))
print(tuple2)
tuple2 = tuple2 + ((7, 8),) # adding a new tuple to the existing tuple
print(tuple2)
list2 = list(tuple2)
list2.remove((3, 4)) # removing a tuple from the list
tuple2 = tuple(list2) # converting the list back to a tuple
print(tuple2)
