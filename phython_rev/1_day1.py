age = 30
name = "govind"

print(f"my name is {name} and the age is {age}")

string = f"my name is {name} and the age is {age + 3 }"   

print(string)

sur_name = "my surname is {}"

print (f"{string} and {sur_name.format("raj")}")

#school = input("enter your school name: ")
#year = int(input("enter your year: "))

print(f"my school is {input('enter your school name: ')} and I am in year {int(input('enter your year: '))}")

#and or with bool

x = 30 and 5
print(bool(x))

print(x)

y = 30 or 5
print(bool(y))

print(y)

print(bool(0 and 30))
print(bool(0 or 30))

print(not int(y))
print(not bool(x))
