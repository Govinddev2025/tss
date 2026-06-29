#assign variable to a function
def greet(name):
    return f"Hello, {name}!"

greet_function = greet
print(greet_function("Govind"))  # Output: Hello, Govind!

#lamda function

stu = [
    {"name": "Alice", "marks": (85, 90, 78)},
    {"name": "Bob", "marks": (92, 88, 95)},
    {"name": "Charlie", "marks": (76, 84, 80)}
]

stu1 = {
    "avg": lambda marks: sum(marks) / len(marks),
    "sum" : lambda marks: sum(marks)
}

for val in stu:
    avg_marks = stu1["avg"](val["marks"])
    sum_marks = stu1["sum"](val["marks"])
    print(f"{val['name']} - Average Marks: {avg_marks}, Total Marks: {sum_marks}")


#example of a class in Python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

person1 = Person("Alice", 30)
person1.greet()  # Output: Hello, my name is Alice and I am 30 years old.