from abc import ABC, abstractmethod
class Bank(ABC):
    def __init__(self):
        self.__balance=2000
    @abstractmethod
    def withdraw(self):
        pass
class ATM(Bank):
    def withdraw(self):
        print("withdraw from atm")
class Online(Bank):
    def withdraw(self):
        print("pay by online")
a=ATM()
o=Online()
a.withdraw()
o.withdraw()