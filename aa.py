from abc import ABC,abstractmethod

class animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class dog(animal):
    def make_sound(self):
        print("dog class")

obj = dog()
obj.make_sound()

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class paytm(payment):
    def pay(self):
        print("paytm make payment")

class phonepe(payment):
    def pay(self):
        print("phonepe make payment")

paytm=paytm()
phonepe=phonepe()
paytm.pay()
phonepe.pay()