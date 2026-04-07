from abc import ABC, abstractmethod
class Payment:
    @abstractmethod
    def pay(self):
        pass
class UPI(Payment):
    def pay(self):
        print("payment by upi")
class Creditcard(Payment):
    def pay(self):
        print("pay by credit card")
class Debitcard(Payment):
    def pay(self):
        print("pay by debit card")

u=UPI()
c=Creditcard()
d=Debitcard()

u.pay()
c.pay()
d.pay()