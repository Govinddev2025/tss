print("list1 #################################################################")

list1 = [1, 2, 3, 4, 5]

print(list1)
print(list1[0])
print(list1[-1]) # last element
print(list1[1:4]) # elements from index 1 to 3
print(list1[::2]) # every second element
print(list1[::-1]) # reversed list
print(list1[1:]) # elements from index 1 to end
print(list1[:3]) # elements from start to index 2
print(list1[1:4:2]) # elements from index 1 to 3 with step 2
list1.append(6) # adding an element to the end of the list
print(list1)

print("list2 #################################################################")

list2 = [[1, 2], [3, 4], [5, 6]]
print(list2)
print(list2[0])
print(list2[0][0]) # first element of the first sublist
print(list2[2][0]) # first element of the third sublist

print("list append #################################################################")
list2.append([7, 8])
print(list2)
list2[0].append(9) # adding an element to the first sublist
print(list2)
list2.remove([3, 4]) # removing a sublist
print(list2)

print( 1 in list1) # check if 1 is in the list
print( [5, 6] in list2) # check if the sublist [5, 6] is in the list

print("joins #################################################################")
list3 = [1, 2, 3]
print(", ".join(str(x) for x in list3)) # 'join the elements' of the list with a 'comma separator'
print (len(list3)) # 'length of the list'

print("list comprehension #################################################################")
list4 = [x for x in range(1, 6)]
print(list4)
details = [x**2 for x in range(1, 6) if x % 2 == 0] # 'list comprehension' with 'if condition'
print(details)

details = [x**2 if x % 2 == 0 else x**3 for x in range(1, 6)] # 'list comprehension' with 'if else condition'
print(details)

l1 = ["John", "Jane", "Jim"]

result=[f'actual name is {name}'for name in l1] # 'list comprehension' with 'for loop')
print(result)