# num = int(input("enter the number"))
# # for i in range(1,num+1):
# #     print("hello world")
# print("hello world\n"*num)
#fibonacci series
# n = int(input("enter the number:-"))
# a = 0
# b = 1
# for i in range(n):
#     print(a)
#     a,b = b,a+b
#factor
# n = int(input("enter the number :-"))
# # for i in range(1,n+1):
# #     if(n % i == 0):
# #         print(i)
# for i in range(2,n//2+1):
#     print(i if n%i == 0 else "")
#strong number using the while loop
# n = 145
# copy = n
# sum = 0
# while n > 0:
#     a = n % 10
#     fact = 1
#     for i in range(1,a+1):
#       fact = fact * i
#     sum = sum +fact
#     n //= 10
# if copy == sum:
#     print("strong num")
# else:
#     print("not an strong num")
#strong using the for loop
# n = 145
# copy = n
# sum = 0
# for i in str(n):
#     a =int (i)
#     fact = 1
#     for i in range(1,a+1):
#       fact = fact * i
#     sum = sum +fact
# if copy == sum:
#     print("strong num")
# else:
#     print("not an strong num")
#check armstrong
# n = 153
# s = len(str(n))
# copy = n
# sum = 0
# while n > 0:
#     a = n % 10
#     p = a ** s
#     sum += p
#     n // 10
# if copy == sum:
#         print("armstrong")
# else:
#         print("not armstrong")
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
#harsad number
# n = 18
# copy = n
# while n > 0:
#     sum = sum + n % 10
#     n //= 10
# if copy % sum == 0:
#     print("niven number")
# else:
#     print("not a niven number")
#square pattern
# rows = 5
# for i in range(1,rows+1):
#     print("* "*rows)
#right tringle
# rows = 5
# for i in range(1,rows+1):
#     print(" * "*i)
# rows = 10
# for i in range(1,rows+1):
#     print(" "*(rows-i)+"*"*i)
# def add():
#     a = 10
#     b = 20
#     print(a+b)
# add()
# add()
# def add(a,b):
#     print(a+b)
# add(10,20)
# add(10,20)
# def greet():
#     print("how are you")
# def mult(a,b):
#     greet()
#     print(a*b)
# mult(2,10)
# def add(a,b):
#     return a + b  #if function break
#     print("hello")
# print(add(20,40))
# #default fuction
# def baarish(age,food,name="user"):
#     print(f"{age} {name} {food}")
# baarish(20,"pizza","bhauji")
# #recursion
# def count(n):
#     if n == 10:
#         return
#     print(n)
#     count(n+1)
# count(1)
#factorial
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(5))
#list rotation
# l = [1,2,3,4,5,6]
# k = 3
# for i in range(k):
#     last = l[-1]+
#     for j in range(len(l)-1,0,-1):
#         l[j] = l[j-1]
#     l[0] = last
# print(l)
# print(l[-2:]+l[:k+k]) # without loop

