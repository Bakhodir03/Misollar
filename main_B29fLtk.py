#  4-Dars Vaizfa
#1-masala
from time import process_time

# for num in range(1,51):
#     print(num)

#2-masala

# yigindi = 0
# for i in range(10):
#     son = float(input(f"{i+1}-sonni kiriting:=>"))
#     yigindi += son
# print(f"\nKiritilgan 10 ta sonning yig'indisi=>:{yigindi}")

#3-masala

# number = int(input("Son kiriritg:=>"))
# print(f"\n{number} sonining kara jadvali:\n")
# for i in range(1, 11):
#     print(f"{number} × {i} = {number * i}")

#4-masala

# command = ""
# while command.lower() != "boshla":
#     command = input("Buyruqni kiriting: ")
#     if command.lower() != "boshla":
#         print("Buyruqni kuting...")
#
# print("Dastur ishga tushdi!")


#5-masala

# i=0
# sonnlar = [12,23,5,42,88,7,34]
# for num in sonnlar:
#     if num>30:
#         i+=1
# print(f"30 dan katta sonlar {i} ta")

#6-misol

# while True:
#     word = input("So\'z kiriting:=>")
#     if word=="exit":
#         break
#     print(len(word))
#     ##faqat harlar soni kerak bo'lsa
#     # leter= word.replace(" ","")
#     # print(f" faqat  harflar soni :{len(leter)} ta harf")

#7-misol

# for num in range(100, 0, -1):
#     print(num)

#8-misol

# product = 1
# number = int(input("Son kiriritg:=>"))
# for i in range(1,number+1):
#     product*=i
# print(product)

#9-misol

# num= 0
# word = input("So\'z kiriting:=>")
# for i in word:
#     if i in ["a","e","i","o","u"]:
#         num+=1
# print(num)

#10-misol

# import random
# secret = random.randint(1, 20)
# urunishlar = 0
#
# print("Men 1 dan 20 gacha bir son o'yladim. Uni topa olasizmi?")
#
# while True:
#     son = int(input("Son kiriting: "))
#     print("Iltimos, faqat butun son kiriting:")
#
#     urunishlar += 1
#
#     if son< secret:
#         print("Kattaroq son kiriting!")
#     elif son > secret:
#         print("Kichikroq son kiriting!")
#     else:
#         print(f"Tabriklayman {secret} sonini {urunishlar} urinishda topdingiz.")
#         break
#
