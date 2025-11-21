# from abc import ABC,abstractmethod


# class animal(ABC):

#     @abstractmethod
#     def make_sound(self):
#         pass

# class Dog(animal):
#         def make_sound(self):
#             print("Dog class")

# obj=Dog()
# obj.make_sound()



# class paymnet(ABC):
#      @abstractmethod
#      def pay(self):
#           pass
     
# class paytm(paymnet):
#      def pay(self):
#         print("paytm makes payment")

# class phonepe(paymnet):
#      def pay(self):
#             print("phonepe makes payment")

# paytm = paytm()
# phonepe = phonepe()
# paytm.pay()
# phonepe.pay()

# class payment(ABC):
#      @abstractmethod
#      def pay(self):
#           pass

# class paytm(payment):
#      def pay(self):
#           print("paytm make payment")
# class phonepe(payment):
#      def pay(self):
#           print("phonepe make payment")

# paytm=paytm()
# phonepe=phonepe()
# paytm.pay()
# phonepe.pay()

# class demo(ABC): #abstract class
#      @abstractmethod
#      def show():
#           pass

# class demo2(demo):
#      def show(self):
#           print("this is demo2 class")

# obj=demo2()
# obj.show()


# class rule(ABC):
#      @abstractmethod
#      def perimeter(self):
#           pass
#      @abstractmethod
#      def area(self):
#           pass
# class square(rule):
#      def __init__(self,side):
#           self.side = side
#      def area(self):
#           print(f"this is area method{self.s}")
# class circle:
#      def __init__(self,radius):
#           self.radius=radius
# obj=square(10)
# obj.area()
# obj.perimeter()

from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def make_sound():
        pass
class dog(animal):
    def make_sound(self):
        print("this is dog class")

class lion(animal):
    def make_sound(self):
        print("this is lion class")

obj=dog()
obj.make_sound()
obj2=lion()
obj2.make_sound()