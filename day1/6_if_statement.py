#if statement in python

if 5 > 3:
    print("5 is greater than 3")
    print("This is inside the if block")

list1 = [1, 2, 3, 4, 5]
list2 = [1, 2, 3, 4, 5]
value = input("Enter a value to check if it is in the list: ")
if int(value) in list1:
    print(f"{value} is in the list")
else:
    print(f"{value} is not in the list")


#sample of if-elif-else statement
age = int(input("Enter your age: "))
if age < 18:
    print("You are a minor")
elif age >= 18 and age < 65:
    print("You are an adult")
else:
    print("You are a senior citizen")

