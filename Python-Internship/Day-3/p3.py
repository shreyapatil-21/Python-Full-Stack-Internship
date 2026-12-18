from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):
    def pay(self, amount):
        print("Paid Rs.", amount, "using UPI")


class CreditCard(Payment):
    def pay(self, amount):
        print("Paid Rs.", amount, "using Credit Card")


payment1 = UPI()
payment2 = CreditCard()

payment1.pay(1000)
payment2.pay(2000)
