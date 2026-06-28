print("sets #################################################################")
set1 = {1, 2, 3, 4, 5}
print(set1)
print(1 in set1) # check if 1 is in the set
print(6 in set1) # check if 6 is in the set
print(set1 & {1, 2}) # check if the set {1, 2} is a subset of the set
print(list(set1)[0]) # get the first element of the set
set1.add(6) # adding an element to the set
print(set1)
set1.remove(3) # removing an element from the set
print(set1)


print("set2 #################################################################")
set1 = {1, 2, 3, 4, 5}
set2 = {1, 3, 5, 7, 9, 11, 13, 15}
set4 = set1.intersection(set2) # 'intersection' of set1 and set2 ( below also same result)
print(f'Intersection: {set1 & set2}') # 'intersection' of set1 and set2 (value in both set1 and set2)
print(f'Union: {set1 | set2}') # 'union' of set1 and set2
set3 = set1 - set2 # set1 but not in set2 'difference' of set1 and set2
print(f'Difference set1 not in set2: {set1 - set2}') # 'difference' of set1 and set2
print(f'Difference set2 not in set1: {set2 - set1}') # set2 but not in set1 'difference' of set2 and set1
print(f'Symmetric Difference: {set1 ^ set2}') # 'symmetric difference' of set1 and set2 (elements in either set1 or set2 but not in both)
