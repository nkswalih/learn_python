# method overriding

class Animal:
    def sound(self):
        print("Animal sound")
    
class Dog(Animal):
    def sound(self):
        print("Bark")

class Cat(Animal):
    def sound(self):
        print("Meow")

animals = [Dog(),Cat()]

for a in animals:
    a.sound()

# duck typing

class Car:
    def move(self):
        print("Car is moving")

class Bike:
    def move(self):
        print("Bike is moving")

def vehicle(vehicle):
    vehicle.move()

vehicle(Bike())
vehicle(Car())