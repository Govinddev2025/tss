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
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def greet(self):
        return sum(self.marks)
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
    def __str__(self):
        return f"Person({self.name} : {self.marks})"

for val in stu:
    object1=Person(val["name"],val["marks"])

print(object1.greet())
print(object1)  

#explain classmethod

class foo():
    name = "sjdchbj"

    def kk(self):
        self.name= "dfvhjv"
        print(self.name)

    @classmethod
    def kl(cls):
        cls.name="raj"
        print(cls.name)

    @staticmethod
    def rr():
        print("this is static method")


hh = foo()
hh.kk()
foo.kl() #If we need to call the function using class without creating the object @classmethod
hh.rr()

