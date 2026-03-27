# 1.Create a class Animal with a method eat(). Create a child class Cat and add a method meow(). Access both methods.

class Animal:
    def __init__(self,name):
        self.name=name
        

    def eat(self):
        return f"{self.name}is eating"

class Cat(Animal):
    
    def __init__(self, name, color):
        super().__init__(name)   
        self.color = color

    def meow(self):
        return f"{self.name} says Meow"

    
c1 = Cat("Kitty", "White")
print(c1.eat())
print(c1.meow())


# 2.Create a class Vehicle with attribute brand. Create a child class Bike and print the brand.

class Vehicle:
    def __init__(self,brand):
        self.brand=brand
    def drive(self):
        return f" This {self.brand} car is good to drive"

class Bike(Vehicle):
    def __init__(self, brand,color):
        super().__init__(brand)   
        self.color=color
    def run(self):
        return f" The {self.brand} bike is  {self.color}"

v1=Vehicle("honda""blaCK")
print(v1.drive())
b1=Bike("yamaha","white")
print(b1.drive())
print(b1.run())



#  3.Create a class Person with constructor (name, age). Create Employee class that inherits it and adds salary."


class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def display(self):
        return f" His name{self.name} and his age is {self.age}"

class Employee(Person):
    def __init__(self, name, age,salary):
        super().__init__(name, age)
        self.salary=salary
    

    def display1(self):
        return f"His name{self.name} and his age is {self.age} and his salary is {self.salary}"
    
p1=Person("Rishi","30")
print(p1.display())

e1=Employee("Rishi","30",1000000)
print(e1.display1())