# # print("hello how are you")
# # #this is use to print
# # #2nd line comment
# # avinish = 20
# # abhishek = 22
# # suprit = 25
# # print(suprit,avinish)
# # #type in which you can write your variables
# # #camel case
# # employeeOne = 25
# # #pascal case 
# # employeeone= 23
# # #snake case 
# # EmployeeOne = 45
# # a = 4612233455786 #int
# # print(type(a))
# # b = 12.5 #float
# # print(type(b))
# # c = 12j #complex value
# # print(type(c))
# # s = 'he say "i am arrgant"'
# # print(s)
# # a = True
# # b = False
# # a = "NATURE"
# # print(a[1])
# # a = "NATURE"
# # print(a[1],a[-5])
# # a = "yoo brother"
# # print(a[4:11:1])
# # print(a[:3])
# # a = "today nature is good"
# # print(a[6:12:1])
# # print(a[-14:-8:1])
# # age = 19
# # name = "avinish"
# # print(f"your name is{name}\nyour age is{age}")
# # print(r"your name is",name)
# # age= int ("36")
# # age = int("23")
# # print(age)
# # age = float ("23.25")
# # print(age)
# # height = float(45)
# # print(height)
# # a=bool(25)
# # b=bool("nbb")
# # c=bool(None)
# # print(a,b,c)
# name = int(input("what is your name- ?"))
# age = int(input("what is your age -?"))
# height = float(input("what is your height -?"))
# print("your name is{name} and your age is {age} and your height is{height}")
# n1 = int(input("give your first number :-"))
# n2= int(input("give your second number :-"))
# print(n1+n2)
# a = 12
# b = 3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a**b)
# print(50%7)
# print((5+3)*4)
# num = 10
# num += 20
# num += 40
# print(num)
# a = 15.45 #only int
# b = 13
# print(a + b)
# print("hello" *3)
# # take the input of principal,rate and time and calculate
# # the simple intrest
# p = float(input("tell your principal -"))
# r = float(input("tell your rate of intrest amount -"))
# t = float(input("enter your duration in year -"))
# si = (p*r*t)/100
# print(f"your simple intrest{si}")
# # (==,!=,<,>,<=,>=)
# print(12 >= 12)
# print(10>12)
# print(10==10,20==20)
# #operator
# #and (all have to be equal)
# print(10 == 10 and 12 == 12 and 14 != 78 and 34 > 12)
# all the comparision must be true
# print(10 == 10 and 12 == 12 and 14 != 78 and 34 > 89)
# or oprator(if only is true so all will be true)
# print(10 == 11 or 12 == 12 or 14 != 12 or 34 > 44)
# age = int(input("tell your age :-"))
# if age >=18:
#     print("hello you can vote !!")
# else:
#     print("hello you can not vote!!")
# money = int(input("tell the amount :-"))
# if money == 10:
#     print("choco bar")
# elif money ==20:
#     print("mango dolly")
# elif money == 30:
#     print("i will have cone")
# else:
#     print("i will have meal")
# a = int(input("tell your num:-"))
# b= int(input("tell your num:-"))
# c= int(input("tell your num:-"))
# if a == b and b == c and c== a:
#     print("all are equal !!")
# elif a == b or b == c or c == a:
#     print("any two are equal!!")
# else:
#     print("all are different!!")
# a = int(input("tell your number"))
# b= int(input("tell your number"))
# if a>b:
#     print(f"{a} is greater than{b}")
# elif b > a:
#     print(f"{b} is greater than{a}")
# else:
#     print("both are same")
# gen = input("please tell your gender in char(M or F)")
# if gen == "M" or gen == 'm':
#     print("good morning sir")
# elif gen == "F" or gen == 'f':
#     print("good morning mam")
# else:
#     print("mujhe nhi pata")
# a = int(input("tell your value :-"))
# if a % 2 == 0:
#     print("your number is even")
# else:
#     print("your number is odd ")
# age = int(input("please tell your age:-"))
# if age >= 18:
#     print("you are a valid voter")
# else:
#     print(f"you can vote after{18 - age} years")
# year = int(input("tell your year :-"))
# if year % 100 == 0 and year %400 == 0:
#     print("its a leap year")
# elif (year %100 == 0) or (year %100 != 0 or year %4 == 0):
#     print("it a leap year")
# else:
#     print("not a leap year" )
# al = input("please provide a character :-")
# if al in "aeiouAEIOU":
#     print("its a vowel")
# else:
#     print("its a consonent")
# loop
# a = range(1,20,1)
# for i in a:
#     print(i)6
# for i in range(1,101,2):
#     print("hello world")
# for i in range(20,56,1):
#     print(i)
# for i in range(100,251,1):
#     print(i)
# for i in range(10,-11,-1):
#         print(i)
# for i in range(5,51,5):
#         print(i)
# n = int(input("please tell your number :-"))
# for i in range(n,(n*10)+1,n):
#         print(i)
# n = int(input("tell your number :-"))
# for i in range(n,0,-1):
#         print(i)
# n = int(input("tell your number :-"))
# for i in range(1,11):
#     print(f"{n} * {i}={n*i}")
# a = 0
# a = a +1
# a = a +2
# a = a +3
# a = a +4
# a = a +5
# print(a)
# n = int(input("tell your number :-"))
# n = 5
# s = 0
# for i in range(1,n+1):
#     s = s + i
# print(f"your sum is {s}")
# n = int(input("tell yor number :-"))
# fact = 1
# for i in range(1,n+1):
#     fact = fact *i
#     print(fact)
# # n = int(input("tell your number :-"))
# # even = 0
# # odd = 0
# # for i in range(1,n+1):
# #     if i %2 == 0:
# #         even = even + i
# #     else:
# #         odd = odd + i
# # print(f"your even sum is {even} and your odd sum is {odd}")
# n = 20 
# for i in range(1,n+1):
#     if i %3 == 0 or i %5 == 0:
#         print(i)
# continue statement
# for i in range(1,11):
#     if i == 5 or i == 7 or i == 9:
#         continue
#     print(i)
# break statement
# for i in range(1,11):
#     if i ==5:
#         break
#     print(i)
# for i in range(1,11):
#     print(i)
# else:
#     print("break was not excuted")
# divisibility
# n = int(input("please tell your number :-"))
# for i in range(1,n+1):
#     if n % i == 0:
#         print(i)
# n = int(input("tell your number :-"))
# for i  in range(2,n):
#     if n%i == 0:
#         print("your number is composite")
#         break
#     else:
#         print("yor number is prime")
# n = int(input("tell your number :-"))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count +1
#         if count == 2:
#             print("prime number")
#         else:
#             print("composite number")
# n = int(input("tell your number :-"))
# s = 0
# for i in range(1,n):
#     if n% i == 0:
#      s = s + i
# print(f"your factor sum is {s}")
# n = int(input("please tell your number :-"))
# for  i in range(2,(n//2)+1):
#     if n%i ==0:
#         print("your number is composite")
#         break
# else:
#     print("your number is prime")
# a =456
# a = str(a)
# print(a[0])
# print(a[1])
# print(a[2])
# a = 456789
# while a>0:
#     print(a%10)
#     a = a//10
# a = 1221
# copy = a
# j = 0
# while a > 0:
#     j = j*10 + a%10
#     a = a//10

# if j == copy:
#         print("your number is pallindrome")
# else:
#      print("your number is not pallindrome")
# b = 1221
# copy = b
# rec = 0
# while b > 0:
#     rev = rev * 10 + b %10
#     b = b // 10
# if rev == copy:
#     print("pallindrome number")
# else:
#     print("not a pallindrome")
# a = 145
# copy = 0
# sum = 0
# while a > 0:
#     z = a % 10
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact*i
#     sum = sum+fact
#     a = a // 10
# if sum == :
#     print("your number is strong")
# else:
#     print("not a number is strong")
# HCF (highest common factor)
# a = int(input("tell your number"))
# b = int(input("tell your number"))
# if a <=b:
#     for i in range(a,0,-1):
#         print(i)
# a = int(input("tell your number"))
# b = int(input("tell your number"))
# if a <=b:
#      for i in range(a,0,-1):
#           if a % i == 0 and b % i == 0:
#                print(f"your HCF is {i}")
#                break
# else:
#     for i in range(b,0,-1):
#         if a % i == 0 and b % i == 0:
#             print(f"your HCF is {i}")
#             break
# a = "AVINISH"
# for i in a:
#     print(i)
# a = "NATURE"
# for i in range(0,6):
#     print(a[i])
# a = "NATURE"
# for i in range(len(a)-1,):
#     print(a[i])
# reverse
# a = "NATURE"
# for i in range(len(a)-1,-1,-1):
#     print(a[i])
# a = "BROTHER"
# for i in range(len(a)-1):
#     print(a[i])
# a = "H"
# b = "h"
# print(a.isupper())
# a = "python"
# print(a.upper())
# print(a.lower())
# print(len(a))
# a = "avinish"
# b = "garv"
# a = b
# print(a)
# a = "python"
# print(a [ : : -1])
# a = "HeLlOBrOtHEr"
# b = ""
# c = ""
# for i in a:
#     if i.islower():
#         b = b + i
#     else:
#         c = c + i
# print(b + c)
# a = "A"
# print(ord(a))
# a = "P@#yn28at$&^i5ve"
# char = 0 
# digit = 0
# spchar = 0
# for i in a:
#     if i.isalpha():
#         char = char + 1
#     elif i.isdigit():
#         digit = digit + 1
#     elif i == " ":
#         continue
#     else:
#         spchar = spchar + 1
# print(f"character , \n digit ={digit} \n char = {char} \n spchar = {spchar}")
# a = "P@#yn28at$&^i5ve"
# char = 0
# spchar = 0
# digit = 0
# for i in a:
#     z = ord(i)
#     if(z>= 65 and z <= 90) or (z>= 97 and z <= 122):
#         char = char + 1
#     elif (z >= 48 and z <= 57):
#         digit = digit + 1
#     elif z == 32:
#         continue
#     else:
#         spchar = spchar + 1
# print(f"character , \n digit ={digit} \n char = {char} \n spchar = {spchar}")      
# a = "Hello"
# b = "Hello"
# if len(a) != len(b):
#     print("both the string are different")
# else:
#     for i in range(len(a)):
#         if a[i] == b[i]:
#             continue
#         else:
#             print("both the string are different")
#             break
#     else:
#      print("both the string are same")
# a = "Hello"
# b = "Hello"
# if len (a) != len (b):
#     print("both the string are different")
# else:
#     for i in range(len(a)):
#         if a [i] == b [i]:
#             continue
#         else:
#             print("both the string are different")
#             break
#     else:
#         print("both the string are different")
# s = "Elephant"
# count = 0
# for i in s :
#     if i in "AEIOUaeiou":
#         count += 1
# print(count)
# s = "Elephant"
# #slicing
# # print(s[::-1])
# #using the for loop  
# rev = ""
# for i in range(len(s)-1,-1,-1):
#     rev = rev + s[i]
# print(rev)
# s = "madam"
# if s == s[:: -1]:
#     print("pallndrome")
# else:
#     print("not pallndrome")
# s = "madam"
# rev = ""
# for i in range(len(s)-1,-1,-1):
#     rev += s[i]
# if s == rev:
#     print("pallndrome")
# else:
#     print("not pallndrome")
#stack 