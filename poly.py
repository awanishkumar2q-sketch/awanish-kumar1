# class animal():
#     def show(self):
#         print("this is animal class")

# class dog(animal):
#     def show(self):
#         print("this is dog class")

# obj=dog()
# obj.show()

# #method over loading not supporting by python
# class animal():
#     def show(self):
#         print("this is animal class")

#     def show(self,name):
#         self.name=name
#         print(f"{self.name}")
# class dog(animal):
#     def show(self):
#         print("this is dog class")
    
# obj=animal()
# obj.show()


# # duck typing
# class animal():
#     def show(self):
#         print("this is animal class")

# class dog():
#     def show(self):
#         print("this is dog class")

# obj=dog()
# obj.show()

# obj=animal()
# obj.show()

# class employee():
#     def __init__(self,name):
#         self.name=name

#     def show_details(self):
#         print(f"this is employee class {self.name}")

# class developer(employee):
#     def __init__(self, name):
#         super().__init__(name)
#         self.programming=programming

#     def show_details(self):
        

# class manager(employee):
#     def __init__(self, name,team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def show_details(self):
#         return super().show_details()


