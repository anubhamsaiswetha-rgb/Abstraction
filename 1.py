from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        print("car starts with key")
class Bike(Vehicle):
    def start(self):
        print("Bike start with kick")

c=Car()
b=Bike()

c.start()
b.start()
