#function in python

def sample_function():
    print("This is a sample function")
sample_function() # calling the function

def greet(name):
    print(f"Hello, {name}!")
greet("Govind") # calling the function with an argument

print("Function with return value:")
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(f"The sum is: {result}")

print("Function with default argument:")
def greet_with_default(name="Guest"):
    print(f"Hello, {name}!")
greet_with_default() # calling the function without an argument
greet_with_default("Alice") # calling the function with an argument

print("Function with variable number of arguments:")
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

result = sum_numbers(1, 2, 3, 4, 5)
print(f"The sum is: {result}")
print(f"The sum is: {sum_numbers(10, 20, 30)}")


cars = [
    {"make": "Toyota", "model": "Camry", "year": 2020},
    {"make": "Honda", "model": "Civic", "year": 2019},
    {"make": "Ford", "model": "Focus", "year": 2021}
]

def display_car(make, model, year):
    print(f"Car make: {make}, model: {model}, year: {year}")

for car in cars:
    display_car(car["make"], car["model"], car["year"])

def devide_numbers(a, b):
    if b == 0 or a == 0:
        return "Error: Division by zero is not allowed."
    else:
        return a / b
print(devide_numbers(10, 2)) # Output: 5.0
print(devide_numbers(10, 0)) # Output: Error: Division by zero is not allowed.



