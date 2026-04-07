from abc import ABC, abstractmethod
class Appliance:
    @abstractmethod
    def turn_on(self):
        pass
class Fan(Appliance):
    def turn_on(self):
        print("fan is rotating fast")
class AC(Appliance):
    def turn_on(self):
        print("Ac temperature is cool")
class Washing_Machine(Appliance):
    def turn_on(self):
        print("washing machine turns on")
f=Fan()
a=AC()
w=Washing_Machine()

f.turn_on()
a.turn_on()
w.turn_on()