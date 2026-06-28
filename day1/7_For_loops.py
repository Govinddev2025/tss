#loops in phython
print("for from 0 to 4 loop ##############################################")
for i in range(5): # loop from 0 to 4
    print(i)

print("for from 1 to 10 loop 2 steps #################################################################")
for i in range(1, 10, 2): # loop from 1 to 9 with step 2
    print(i)

print("for from 1 to 10 loop #################################################################")
for i in range(10, 0, -1): # loop from 10 to 1 with step -1
    print(i)

print("using for loop with list #################################################################")
my_list = [1, 2, 3, 4, 5]
for item in my_list:
    print(item)

print("using for loop with tuple #################################################################")
my_tuple = (1, 2, 3, 4, 5)
for item in my_tuple:
    print(item)

print("using for loop with set #################################################################")
my_set = {1, 2, 3, 4, 5}
for item in my_set:
    print(item)

print("using for loop with dictionary #################################################################")
my_dict = {"a": 1, "b": 2, "c": 3}
for key, value in my_dict.items():
    print(f"{key}: {value}")

print("using for loop with nested list #################################################################")
nested_list = [[1, 2], [3, 4], [5, 6]]
for sublist in nested_list:
    for item in sublist:
        print(item)

print("using for loop with nested dictionary #################################################################")
dict1 = (
    {"a": 1, "b": 2, "c": 3},
    {"d": 4, "e": 5, "f": 6},
    {"g": 7, "h": 8, "i": 9}
)

for item in dict1:
    for key, value in item.items():
        print(f"{key}: {value}")

print("using for loop with nested tuple #################################################################")
tuple1 = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)
for sublist in tuple1:
    for item in sublist:
        print(item)

print("using for loop with nested set #################################################################")
set1 = (
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
)
for sublist in set1:
    for item in sublist:
        print(item)

print("using for loop with nested list and dictionary #################################################################")
nested_list_dict = [
    {"a": 1, "b": 2},
    {"c": 3, "d": 4},
    {"e": 5, "f": 6}
]
for item in nested_list_dict:
    for key, value in item.items():
        print(f"{key}: {value}")    

print("using for loop with nested list and tuple #################################################################")
nested_list_tuple = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
]
for item in nested_list_tuple:
    for subitem in item:
        print(subitem) 
print("using for loop with nested list and set #################################################################")
nested_list_set = [
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
]
for item in nested_list_set:
    for subitem in item:
        print(subitem) 

print("using for loop with nested dictionary and list #################################################################")
nested_dict_list = {
    "dict1": [{"a": 1, "b": 2}, {"c": 3, "d": 4}],
    "dict2": [{"e": 5, "f": 6}, {"g": 7, "h": 8}]
}
for key, value in nested_dict_list.items():
    print(f"{key}:")
    for item in value:
        for subkey, subvalue in item.items():
            print(f"  {subkey}: {subvalue}")