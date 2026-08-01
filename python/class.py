class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print(f"name is:{self.name} and age is:{self.age}")

s=Student("Aswin",22)
s.display()