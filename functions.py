# #function
# def add():
#     a = int(input("enter number:"))
#     b = int(input("enter number:"))
#     print(a+b)
# add() #functions calling
# def add():
#     a = int(input("enter number:"))
#     b = int(input("enter number:"))
#     return a+b #it recat as break function
# #print(add())
# def voting():
#     age = int(input("enter your age"))
#     if age>=18:
#             print("eligible for voting")
#             print(add())
#     else:
#         print("not eligible for vote")
# voting()
# def add(a,b): #parameters
#     print(a+b)
# add(3,4) #arguments
# def voting(age,name):
#     if age > 18:
#         print(f"{name} you can vote")
#     else:
#         print(f"{name} you cannot vote")
# voting(19,"abhishek")
# voting(15,"garv")
#stack
#parameters #arguments
# def add(a,b):
#     print(a*b)
# add(120,45)
#you cannot provid a positional argument after a keyword argument
#but you can provid a keyword argument after a positional argument
# def registration(name,number,mail,NRI_country="india"):
#     print(NRI_country)
# registration("Avinish",9006655246,"avinish@gmail.com",NRI_country="China")
# def hello():
#     hello2()
#     print("hello 1")
# def hello2():
#     hello3()
#     print("hello 2")
# def hello3():
#     hello4()
#     print("hello 3")
# def hello4():
#     print("hello 4")
# hello()
#printing 1 - 20 without loops
# def count(n):
#     print(n)
#     if n == 100:
#         return
#     count(n+1)
# count(1)
#reverse
# def count(n):
#     if n == 100:
#         return
#     count(n+1)
#     print(n)
# count(1)
#data structure
# 1. list
# 2. dictionary
# 3. tupple
# 4. set
