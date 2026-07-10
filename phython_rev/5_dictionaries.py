#dictionaries are used to store data in key value pairs
print("dictionaries #################################################################")
dict1 = {"name": "govind", "age": 30, "city": "delhi"}
print(dict1)
print(dict1["name"]) # access the value of the key "name"
print(dict1["age"]) # access the value of the key "age"
list_of_keys = list(dict1.keys()) # get a list of all keys in the dictionary
print(list_of_keys)
list_dict=[
    {"name": "govind", "age": 30, "city": "delhi"},
    {"name": "alice", "age": 25, "city": "mumbai"},
    {"name": "bob", "age": 35, "city": "bangalore"}
]

print(list_dict[1]["name"]) # access the value of the key "name" in the second dictionary in the list


dict1["country"] = "india" # add a new key-value pair to the dictionary
print(dict1)

dict1.pop("city") # remove the key-value pair with the key "city"
print(dict1)


