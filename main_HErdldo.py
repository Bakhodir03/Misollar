#5-vazifa
from ctypes import oledll

#11-masala

# import math
# n = int(input("Son kiriting:=>"))
# if n < 2:
#     print("0 va 1 (yoki manfiy sonlar) tub ham murakkab ham emas.")
# elif n==2:
#     print("tub ham murakkab ham emas.")
# else:
#     tub = True
#     limit = int(math.isqrt(n))
#
#     for d in range(2, limit + 1):
#         if n % d == 0:
#             tub = False
#             break
#
#     if tub:
#         print(f"{n} — tub son.")
#     else:
#         print(f"{n} — murakkab son. Masalan, {d}×{n//d}={n}:")

 #12-masala

# a = 0
# b = 1
# n = int(input("Son kiriting:=> "))
#
# for i in range(n):
#     # a=b
#     # b=a+b
#     a, b = b, a + b
#     print(a)

#13-misol

# word = input("So'z kiriting:=>")
# teskari =""
# for ch in word:
#     teskari= ch + teskari
# print(teskari)

#14-misol

# word = input("So'z kiriting:=>")
# teskari =""
# for ch in word:
#     teskari= ch + teskari
# if teskari==word:
#     print(f"kiritilgan so\'z palidrom=>{word}")
# else:
#     print("kirilga so\'z palidrom emas")

#15-misol

# sonlar = [34, 1, 58, 6, 90, 12, 43]
# max_num = float('-inf')
# min_num = float('inf')
# for i in sonlar:
#     if i > max_num:
#         max_num = i
#     if i < min_num:
#         min_num = i
# print(f"Listdagi eng katta son: {max_num}\nEng kichik son esa: {min_num}")

#16-misol

# h = int(input("yulduschalar qancha baland bo'lishini kiritng:=>"))
# for i in range(h):
#     bosh_joy=h-i-1
#     yulduz=2*i+1
#     print(" " * bosh_joy + "*" * yulduz)

#17-misol

# number = int(input("Son kiriting:=>"))
# teskarilash = 0
# while number>0:
#     oxirgi_son = number % 10
#     teskarilash = teskarilash*10+oxirgi_son
#     number=number//10
# print(teskarilash)

#18-misol

# number = int(input("Son kiriting:=>"))
# teskarilash = 0
# yigindi=0
# while number>0:
#     oxirgi_son = number % 10
#     yigindi+=oxirgi_son
#     number=number//10
# print(yigindi)

#19-misol

# import  math
#
# number = int(input("Son kiriting:=>"))
# lst = []
# teskarilash = 0
# while number>0:
#     oxirgi_son = number % 10
#     lst.append(oxirgi_son)
#     number=number//10
# print(lst)
# yiginndi = 0
# for num in lst:
#     yiginndi+=math.pow(num,3)
# print(yiginndi)

#20-misol

# onlik_sanoq = int(input("O\'nlik sanoq sistemasidagi son kiriting:=>"))
# ikkilik=""
# while onlik_sanoq>0:
#     qoldiq = onlik_sanoq%2
#     ikkilik= str(qoldiq)+ikkilik
#     onlik_sanoq//=2
# print(ikkilik)










