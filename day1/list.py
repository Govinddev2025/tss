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

print("list2 #################################################################")

list2 = [[1, 2], [3, 4], [5, 6]]
print(list2)
print(list2[0])
print(list2[0][0]) # first element of the first sublist
print(list2[2][0]) # first element of the third sublist

print("list append #################################################################")
list2.append([7, 8])
print(list2)
