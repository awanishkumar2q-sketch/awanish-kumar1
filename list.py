
# #list = list is a mutable data structure
# l = [10,"garba",89.13,True]
# print(l[-4])
# print(l[-3])
# print(l[-2])
# print(l[-1])
# l[1] = "dandiya"
# print(l)
# l[-1]=False
# print(l)
# print(l[0])
# print(l[1])
# print(l[2])
# print(l[3])
# for i in range(len(l)):
#     print(l[i])
# l = [50,"python",89.13,True]
# for i in l:
#  print(l)
# #  slicing
# l = [10,20,30,40,50]
# # print(l[:4])
# print(l[-1:-4:-1])
# methods
# append
# extend
# insert
# pop
# del
# remove
# l = [10,20,30,40,50]
# for i in range(len(l)):
#     print(l[i])
# l1 = [10,20,30,40,50]
# l.append (40)
# l.insert(1,50)
# l2 = [40,50,60]
# l1.extend(l2)
# # print(l1)
# l = [-10,-23,45,63,-8,4,-5]
# pos = []
# neg = []
# for i in l:
#     if i < 0:
#         neg.append(i)
#     else:
#         pos.append(i)
# print(pos)
# print(neg)
# l = [10,20,30,40,50]
# l.pop() # if index given automatic delete in last value
# l.remove(30)
# l.clear()
# del(l)
# print(l)
# l = [2,7,10,14,20]
# target = 9
# for i in range(len(l)-1):
#     if l[i]+l[i+1] == target:
#         print(l[i],l[i+1])
#         break
# l = [2,10,7,14,20]
# target = 9
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]+l[j] == target:
#          print(l[i],l[j])
#          break
#deep copy
# a = [10,20,30.40,50]
# b = a.copy()
# b [0]= 100
# print(a)
# a = [10,20,30.40,50]
# b = a
# b[2] = 100
# print(a)
# size = int(input("enter size of list :-"))
# l = []
# for i in range(size):
#     a = int(input("enter your value:-"))
#     l.append(a)
#print(l)
# l = [1,2,3,4,5]
# # print(l[::-1])
# l2 = []
# for i in range(len(l)-1,-1,-1):
#     l2.append(5)
# print(l2)
# n = int(input("enter size :-"))
# l = []
# sum = 0
# for i in range(n):
#     a = int(input("enter element :-"))
#     l.append(a)
#     sum = sum + a
# print(sum)
# l = [10,30,40,50]
# sum = 0
# for i in l:
#     sum = sum + i
# print(f"mean of your list is {sum/len(l)}")
# #sorting,searching
# a = [12,45,23,89,4567,89,12,46,89,345,23]
# search =345
# for i in range(len(a)):
#     if a[i] == search:
#         print(f"your {a[i]} is at {i} index")
#         break
# else:
#     print("sorry no such element exist")
# #lbinary search (sorted list)
# a = [100,200,300,400,500,600,700,800,900,1000,1100,1200,1300,1400,1500]
# search = 1400
# low = 0
# high = len(a)-1
# mid = (low + high)//2
# while low <= high :
#     if a [mid] == search:
#         print(f"element found at index {mid}")
#         break
#     elif a[mid]> search:
#         low = mid - 1
#         mid = (low + high)//2
#     elif a[mid] < search:
#         high = mid + 1
#         mid = (low + high)//2
# else:
#     print("sorry so much elemnet exist")
# def search(a,s):
#     for i in range(len(a)):
#         if a[i] == s:
#             return f"element found at index {i}"
# a = [10,20,30,40,50,60,70]
# print(search(a,70))
# print(search(a,80))
# def binary_search(a,s):
#     start = 0
#     end = len(a)-1
#     mid = (start + end)//2
#     while start <= end:
#         if a[mid] == s:
#             return f"element found at index{mid}"
#         elif a[mid] > s:
#             end =  mid - 1
#             mid = (start + end)//2
#         elif a[mid] >s:
#             start = mid -1
#             mid = (start + end)//2
#             return "no such element found"
# a = [10,20,30,40,50,60]
# print(binary_search (a,50))
# print(binary_search (a,60))
# a = [12,56,78,80,90]
# for i in range(len(a)-1):
#     if a[i] > a[i+1]:
#         print("your list is not sorted")
#         break
# else:
#     print("your list is sorted")
# bubble sort
# a = [65,67,98,34,45,900,76,55,78,64]
# for j in range(len(a)):
#    for i in range(len(a)-1):
#     if a[i] > a[i+1]:
#         a[i],a[i+1]
#         a[i],a[i+1] = a[i+1],a[i]
# print(a)
# def sorting(a):
#    for j in range(len(a)):
#      for i in range(len(a)-1):
#       if a[i] > a[i+1]:
#         a[i],a[i+1]
#      a[i],a[i+1] = a[i+1],a[i]
#      return a
# print(sorting([65,67,98,34,45,900,76,55,78,64]))
#find the lerget element of list
# l = [2,96,77,145,20]
# max_val= l[0]
# index = 0
# for i in range(len(l)-1):
#     if max_val < l[i+1]:
#         max_val = l[i+1]
#         index = i + 1
# print(max_val,index)
#smallest element 
# l = [2,96,69,77,145,20]
# max_val= l[0]
# index = 0
# for i in range(len(l)-1):
#     if max_val > l[i+1]:
#         max_val = l[i+1]
#         index = i + 1
# print(max_val,index)
# l = [2,96,69,77,145,20]
# max = l[0]
# sec_max = l[0]
# for i in range(len(l)-1):
#     if l[i] > max:
#         sec_max = max
#         max = l[i]
# print(sec_max)
# l = [2,96,69,77,145,20]
# max = l[0]
# sec_max = l[0]
# for i in range(len(l)):
#     if l[i] > max:
#         sec_max = max
#         max = l[i]
#     elif l[i] > sec_max:
#         sec_max = l[i]
# print(sec_max)

