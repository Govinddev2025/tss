#enumerate function in python

list1 = ['a', 'b', 'c', 'd', 'e']
for index, value in enumerate(list1): #the index will start from 0
    print(f"Index: {index}, Value: {value}")

for index, value in enumerate(list1, start=1): #the index will start from 1 instead of 0
    print(f"Index: {index}, Value: {value}")
