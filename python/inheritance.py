class Animal:

    def speak(self):
        print("Animal make sound")

class Dog(Animal):
    pass

d = Dog()
d.speak()