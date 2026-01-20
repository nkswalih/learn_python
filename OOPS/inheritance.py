class Animal:
    def __init__(self,name):
        self.name = name
    def Speak(self):
        print("Animal speaks")

class Dog(Animal):
    def __init__(self,name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        print("Dog barks")

dog1 = Dog("Dog","Dobermann")

dog1.Speak() #parent inhertit
dog1.bark() #child inherit
print(dog1.breed)