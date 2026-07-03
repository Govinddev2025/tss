#error exception

try:
    a=int(input())
    b=int(input())
    print(a+b)
except Exception as e:
    print("Invalid input. Please enter a valid integer.", e)

#sample code for exception handling

try:
    a=int(input())
    b=int(input())
    print(a+b)
except Exception as e:
    print("Invalid input. Please enter a valid integer.", e)

#another example

try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError: # Handle division by zero error
    print("Error: Division by zero is not allowed.")

#another example

try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError: # Handle division by zero error
    print("Error: Division by zero is not allowed.")
except Exception as e:
    print("An error occurred:", e)

