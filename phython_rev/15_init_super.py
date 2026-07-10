#super(). practice

class Parent:
    def __init__(self):
        print("Parent constructor called")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor called")

c = Child()

#super(). method overriding

class Parent:
    def show(self):
        print("Parent show method")

class Child(Parent):
    def show(self):
        super().show()
        print("Child show method")

c = Child()
c.show()

#super(). with multiple inheritance

class Parent1:
    def show(self):
        print("Parent1 show method1")

class Parent2:
    def show(self):
        print("Parent2 show method1")

class Child(Parent1, Parent2): # only Parent1 method will be called because of MRO (Method Resolution Order) only left side class method will be called first
    def show(self):
        super().show()
        print("Child show method1")

c = Child()
c.show()

#super(). with multi-level inheritance

class GrandParent:
    def show(self):
        print("GrandParent show method")

class Parent(GrandParent):
    def show(self):
        super().show()
        print("Parent show method")

class Child(Parent): # here super() will call parent class however parent class will call grandparent class method because of super() in parent class
    def show(self):
        super().show()
        print("Child show method")

c = Child()
c.show()

# using super() in __init__() method with multiple inheritance using values

class Parent1:
    def __init__(self,age):
        self.age = age
        print("Parent1 age can be", self.age*3)

class Parent2(Parent1):
    def __init__(self,age):
        super().__init__(age)
        self.age = age
        print(f"Parent2 age can be {self.age*2}")

class Child(Parent2):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__(self.age)
        print("Child constructor called")

c = Child("John", 25)
print(c)
