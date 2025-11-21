# #inheritance
# class A():
#     def greet(self):
#         print("hello how are you")

# class B(A):
#     pass
# obj =B()
# obj.greet()

# class Reebook(): #parent class base class
#     def show(self):
#         print("this is reebook company")


#         def bag(self):
#             print("Reebook manufacture bags")

# class bata(Reebook):
#     def show2(self):
#         print("this is bata class inheritance by Reebook class")

# person1=Reebook()
# person1.show()

# person2=bata()
# person2.show()
# person2.bag()

#multiple inheritance
# class parent1():
#     def show1(self):
#         print("this is parent1 class ")

# class parent2():
#     def show2(self):
#         print("this is parent2 class")

# class child(parent1,parent2):
#     def show3(self):
#         print("this is child class") 

# obj=child()
# obj.show1()
# obj.show2()
# obj.show3()


# class factory():
#     def __init__(self,location,capacity):
#         self.location=location
#         self.capacity=capacity

#     def show(self):
#         print(f"this is factory class with{self.location} and {self.capacity}")

# class reebook(factory):
#     def __init__(self, location, capacity,brand_name):
#         super().__init__(location, capacity)
#         self.brand_name=brand_name

#     def show2(self):
#         print(f"this is reebook class with {self.location},{self.capacity} and {self.brand_name}")

# obj=reebook("patna",33.38,"ms dhoni")
# obj.show2()/

# class A:
#     def show(self):
#         print("this is A class")

#     def details(self):
#         print("this is superparent class")

# class B(A):
#     def show2 (self):
#         print("this is B class")

# class C(B):
#     pass

# obj =C()
# obj.show2()
# obj.details()

# class A:
#     def show(self):
#         print("this is show method")

#     def __init__(self):
#         print("this is parent class")

# class B(A):
#         def __init__(self):
#             print("this is B class")

# class C(B):
#     def __init__(self):
#         B.__init__(self)
#         A.__init__(self)

# obj = C()
# obj.show()
# class a():
#     def show(self):
#         print("this a class")

# class b():
#     def show2(self):
#         print("this is b class")

# class c(a):
#     pass
# obj=c()
# obj.show()
# obj=b()
# obj.show2()
# class factory():
#     def __init__(self,name,location):
#         self.name = name
#         self.location = location

#     def show(self):
#         print(f"{self.name} and {self.location}")

# class shoes(factory):
#     def __init__(self, name, location,shoes_size):
#         super().__init__(name, location)
#         self.shoes_size = shoes_size
#     def show2(self):
#         print(f"{self.name}{self.location}{self.shoes_size}")
# class Tshirt(factory):
#     def __init__(self, name, location,Tshirt_color):
#         super().__init__(name, location)
#         self.Tshirt_color = Tshirt_color
#     def show3(self):
#         print(f"{self.name}{self.location}")
