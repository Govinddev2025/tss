#zip in python

print("Zipping two lists together:")
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c', 'd', 'e']
zipped = list(zip(list1, list2))
print(zipped)

print("Unzipping the zipped list:")
unzipped = list(zip(*zipped))
print(unzipped)

print("zipping dictionaries:")
dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'a': 4, 'b': 5, 'c': 6}
zipped_dicts = list(zip(dict1.items(), dict2.items()))
print(zipped_dicts)
