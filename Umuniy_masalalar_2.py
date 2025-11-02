# Python Dasturlashga Oid Tavsifli Vazifalar
import math
from random import random
import string
import time

#1-missol
# name = input("Ismingizni kiritring:").capitalize()
# print(F"Salom {name}!  Python dasturlashga xush kelibsiz!")

#2-masala

# yil = input("Tug'ilgan yilingizni kiriting:->")
#
# try:
#     yil = int(yil)
#     yosh = 2025 - yil
#     print(f"Siz {yosh} yoshdasiz!")
# except:
#     print("Kiritilgan ma'lumotlar noto'g'ri.")

#3-misol
# number_1  = float(input("Son kiriting:->"))
# number_2  = float(input("Son kiriting:->"))
#
# print("Yogindisi:=>",number_1 + number_2)
# print("Ayirmasi=>",number_1 - number_2)
# print("Bo'linmasia=>",number_1 / number_2)
# print("Ko'paymasi",number_1 * number_2)

#4-misol
# num = int(input("Son kiriting:->"))
# if  num ==0:
#     print("Kiritildan son 0 gaten:")
# elif num %2 ==0:
#     print(F"kiritilgan {num} juf son ")
# else:
#     print(F"kiritilgan {num} toq son")

#5-misol
# num1 = float(input('Son  kriting: num1='))
# num2 = float(input('Son  kriting: num2='))
# num3 = float(input('Son  kriting: num3='))
#
# if (num1>num2) and (num1>num3):
#     print("Eng katta  son",num1)
# elif (num2>num1) and(num2>num3):
#     print("eng katta son",num2)
# else:
#     print(" Eng katta sson",num3)


#6-misol

# meva = ["olma", "banan", "anor", "uzum", "nok"]
#
# for i in meva:
#     print(F"{i} -  {len(i)} harf")


#7-misol
# # friend = {"Alijon":21,"Samandar":22,"Sanjar":23}
# friend = {}
# name = input("Ism kiriting:")
# ege = input("yosh kiriting:")
# friend[name] = ege
# for key, value in friend.items():
#     print(F"{key}\tning\tyoshi\t{value} da")

#8-misol

# for i in range(1,11):
#     print(F"{i}-{int(math.pow(i,2))}")

#9-misol

# secret = "salom churvaqalr"
# posword = input("Parolni kiriting:->")
#
# if posword ==  posword:
#     print("Xus kelibsz!")
# else:
#     print("Parol noto'g'ri, qayta urinib ko'ring")

#10-misol
# kinolar = []

# for i in range(5):
#     film = input(f"{i+1}-kino nomini kiring->")
#     kinolar.append(film)
#
# print("\nSiz yaxshi ko\'rgan kinolaringiz")
# for index, film in enumerate(kinolar, start=1):
#     print(f"{index}. {film}")


#  Standart (O'rta) Daraja

#1-misol

# n = int(input("son kiriting n="))
#
# kopaytma = 1
# for i in range(1,n+1):
#     kopaytma*=i
# print(kopaytma)

#2-misol

# n = int(input("K ni kiriting: n= "))
#
# if  n>=2:
#     tub=True
#     for i in range(2, n):
#         if n % i == 0:
#             tub = False
#             break
#
#     if tub:
#         print(f"{n} - tub son")
#     else:
#         print(f"{n} - tub son emas")
# else:
#     print("2dan kattta son kiriting")

#3-misol

# matn = input("Ixtiyoriy matn kiriting: ")
# harf= 0
# raqam= 0
# joy= 0
# for belgi in matn:
#     if belgi.isalpha():
#         harf+= 1
#     elif belgi.isdigit():
#         raqam+= 1
#     elif belgi.isspace():
#         joy= 1
#
# print(f"Matnda {harf} harf\n{raqam} raqam\n{joy} bo'sh joy bor")


#4-misol
#
# num1 = float(input("son kiriting num1="))
# num2 = float(input("son kiriting num2="))
# amal = input("matematik amal kiritng->")
#
# if amal=="+":
#     yigind = num1 + num2
#     print(F"{num1} + {num2} = {yigind}")
# elif amal =="-":
#     ayirma = num1 - num2
#     print(f"{num1} - {num2} = {ayirma}")
# elif amal =='*':
#     kopaytma = num1 * num2
#     print(f"{num1} * {num2} = {kopaytma}")
# elif amal =="/":
#     if num2 == 0:
#         print("Nolga bo'lish mumkin emas!")
#     else:
#         bolinma = num1 / num2
#         print(f"{num1} / {num2} = {bolinma}")
# else:
#     print("faqat matematik amal kiriting")

#5-missol

# a = int(input(" intervalini boshlanish nunqtasini  keiriting a="))
# b = int(input(" intervalini tugash  nunqtasini  keiriting b="))
#
# if a < b and a > 0 and b > 0:
#     print(f"\n{a} va {b} orasidagi tub sonlar")
#     for son in range(a, b + 1):
#         if son < 2:
#             continue
#         tub = True
#         for i in range(2, son):
#             if son % i == 0:
#                 tub = False
#                 break
#         if tub:
#             print(son, end=' ')
#
# else:
#
#     print("a ni b dan kichik kiriting va musbat sonlar kiriting:")

#6-misol

# Ikki ro'yxat yarating: list1 = [1, 2, 3, 4, 5], list2 = [3, 4, 5, 6, 7]
# Birinchi ro'yxatda bor, ikkinchisida yo'q elementlarni toping
# "list1 da bor, list2 da yo'q: [1, 2]" ko'rinishida chiqaring
# set() va difference() metodlaridan foydalanmagan holda bajaring


# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
#
#
# faqat_list1da = []
#
# for element in list1:
#     if element not in list2:
#         faqat_list1da.append(element)
#
# print(f"list1 da bor element list2da yo'q  {faqat_list1da} ")

#7-misol
"""Lug'atni Qiymat Bo'yicha Saralash
Talabalar va ularning baholaridan iborat lug'at yarating:
{"Ali": 85, "Vali": 72, "Hasan": 90, "Husan": 68}
Lug'atni baholar bo'yicha kamayish tartibida saralang
sorted() va lambda funktsiyasidan foydalaning
"1. Hasan - 90", "2. Ali - 85", ... ko'rinishida chiqaring"""

# talabalar = {"Ali": 85, "Vali": 72, "Hasan": 90, "Husan": 68}
#
# saralangan_talabalar = sorted(talabalar.items(), key=lambda x: x[1], reverse=True)
#
# for index, (ism, baho) in enumerate(saralangan_talabalar, start=1):
#     print(f"{index}. {ism} - {baho}")

#8-misol

# text = input("matn kiriting->").lower()
# revarse_text=text[::-1]
# if revarse_text==text:
#     print("Bu palindrom")
# else:
#     print("Bu palindrom emas")
#9-misol

# numbers = input("vergul  bilan son keiring:->").split(",")
# print("kiritilgani",numbers)
# takrorlanmagani = []
# for num in numbers:
#     if numbers.count(num) == 1:
#         takrorlanmagani.append(num)
#
# print("takrorlanmagani",takrorlanmagani)

#10-misol
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
#
# birlashma = set1.union(set2)
# print(f"Bilashma: {birlashma}")
# kesishma = set1.intersection(set2)
# print(f"Kesishma {kesishma}")
# farqi = set1.difference(set2)
# print(f"Farqi {farqi}")

#Hard (Qiyin) Daraja
#1-msiol


#1Son Topish O'yini
"""Son Topish O'yini
random modulidan foydalanib, 1-100 oralig'ida tasodifiy son tanlang
Foydalanuvchi sonni topgunigacha undan taxminlar so'rang
Har bir taxmin uchun "Katta" yoki "Kichik" degan maslahat bering
Topganda "Tabriklayman! Siz [urushlar_soni] urinishda topdingiz" deb chiqaring
"""
import random

# n = random.randint(1, 100)
# print("son topish o'yini")
#
# urunishlar_son=0
#
# while True:
#     num = int(input("son kiriting=>"))
#     urunishlar_son += 1
#     if num==n:
#         print(f"siz {urunishlar_son} urunishda da topdingiz")
#         break
#     elif num>n:
#         print("Katta")
#     elif num<n:
#         print("kichkina")

"""Foydalanuvchidan matn va siljish sonini (n) so'rang
Har bir harfni alifboda n ta keyingi harf bilan almashtiring
Masalan: n=1, "abc" -> "bcd"; "z" -> "a"
Kodlangan matnni chiqaring
Katta-kichik harflarni saqlab qoling
"""

# matn = input("Matn kiriting->")
# n = int(input("siljish sonini kiriting->"))
#
# kodlangan =""
#
# for belgi in matn:
#     if belgi.isalpha():
#         if belgi.islower():
#             kodlangan += chr((ord(belgi) - ord('a') + n) % 26 + ord('a'))
#         elif belgi.isupper():
#             kodlangan += chr((ord(belgi) - ord('A') + n) % 26 + ord('A'))
#     else:
#         kodlangan += belgi
#
# print("shifilangan matn", kodlangan)

#3-misol


"""Murakkab Kalkulyator
Foydalanuvchidan matematik ifoda kiritishini so'rang (masalan: "2*(3+4)")
eval() funktsiyasidan foydalanmagan holda ifodani hisoblang
Qavslarni, operatorlar ketma-ketligini hisobga oling
"2*(3+4) = 14" ko'rinishida javob qaytaring
"""
# mat_ifoda = input("Ifodani kiriting (masalan: 2+3*4/2)->")
#
# # 1. Bo‘sh joylarni olib tashlash
# mat_ifoda = mat_ifoda.replace(' ', '')
#
# # 2. Raqamlar va amallarni alohida ro'yxatlarga ajratish
# sonlar = []
# amallar = []
# raqam = ''
#
# for belgi in mat_ifoda:
#     if belgi.isdigit() or belgi == '.':
#         raqam += belgi
#     else:
#         sonlar.append(float(raqam))
#         amallar.append(belgi)
#         raqam = ''
# sonlar.append(float(raqam))
#
# i = 0
# while i < len(amallar):
#     if amallar[i] == '*':
#         natija = sonlar[i] * sonlar[i+1]
#         sonlar[i] = natija
#         del sonlar[i+1]
#         del amallar[i]
#     elif amallar[i] == '/':
#         natija = sonlar[i] / sonlar[i+1]
#         sonlar[i] = natija
#         del sonlar[i+1]
#         del amallar[i]
#     else:
#         i += 1
#
# i = 0
# while i < len(amallar):
#     if amallar[i] == '+':
#         natija = sonlar[i] + sonlar[i+1]
#     elif amallar[i] == '-':
#         natija = sonlar[i] - sonlar[i+1]
#     sonlar[i] = natija
#     del sonlar[i+1]
#     del amallar[i]
#
# print(f"{mat_ifoda} = {sonlar[0]}")

#4-masala
"""Foydalanuvchidan matn kiritishini so'rang va uni "output.txt" fayliga yozing
Fayldan o'qib, undagi:
Qatorlar soni
So'zlar soni (split())
Belgilar soni
ni hisoblab chiqaring
"Faylda 5 qator, 23 so'z va 145 belgi bor" ko'rinishida chiqaring

"""



# matn = input("Matn kiriting->")
# with open("output.txt", "w", encoding="utf-8") as fayl:
#     fayl.write(matn)
#
# with open("output.txt", "r", encoding="utf-8") as fayl:
#     mazmun = fayl.read()
#     qator_soni = mazmun.count('\n') + 1 if mazmun else 0
#     soz_soni = len(mazmun.split())
#     belgi_soni = len(mazmun)
#
# print(f"Faylda {qator_soni} qator\n{soz_soni} so'z \n{belgi_soni} belgi bor.")


#5-misol

# games = {
#     "The Witcher 3": 97,
#     "Cyberpunk 2077": 86,
#     "Red Dead 2": 96,
#     "God of War": 95,
#     "GTA V": 93
# }
#
# top_games = sorted(games.items(), key=lambda x: x[1], reverse=True)[:3]
# for i, (game, rating) in enumerate(top_games, start=1):
#     print(f"{i}. {game} - {rating}")

#6-msol

# matrix = [[1, 2], [3, 4]]
#
# # [1, 2]==>[3,1] 1ni indexsi  1,1 dan 1,2 da otyapti 2 niki 1,2dan 2,2 otyapti
# # [3, 4]   [4,2]
#
# bosh= [[0, 0], [0, 0]]
#
# for i in range(2):
#     for j in range(2):
#         bosh[j][1 - i] = matrix[i][j]
#
# for m in bosh:
#     print(m)

#7-misol

# numbers = [2, 5, 8, 12, 16, 23, 38, 45, 56]
# target= int(input("topmmooqch bo'lgan sonni kiriting->"))
#
# left = 0
# right = len(numbers) - 1
# found = False
#
# while left <= right:
#     mid = (left + right) // 2
#
#     if numbers[mid] == target:
#         print(f"{target}  qidirgansoningiz  {mid}-indeksda joylashgan")
#         found = True
#         break
#     elif numbers[mid] < target:
#         left = mid + 1
#     else:
#         right = mid - 1
# if not found:
#     print(f"{target} qidiragn soniningiz topimadi")


#8-misol

# n = int(input("Parol uzunligini kiriting-->"))
# hamma_belgilar = string.ascii_letters + string.digits + "!@#$%^&*"
# password = ''.join(random.choices(hamma_belgilar, k=n))
# print(f"generatsa qilingan parol:\t{password}")

#9-misol
# talabalr = {
#     "Ali": {"Matem": 85, "Fizika": 90},
#     "Vali": {"Matem": 80, "Fizika": 84},
#     "Sami": {"Matem": 92, "Fizika": 88}
# }
#
# ortacha = {}
# for ism, baxo in talabalr.items():
#     avg = sum(baxo.values()) / len(baxo)
#     ortacha[ism] = avg
#
# sorted_avg = sorted(ortacha.items(), key=lambda x: x[1], reverse=True)
#
# for i, (name, avg) in enumerate(sorted_avg, start=1):
#     print(f"{i}. {name} - {avg}")

#10-misol


# poison = int(input("Zahar qaysi idishda,1,2,3)->"))
# print("Sichqon 1-idishdan ichmoqd.")
# time.sleep(5)
# if poison == 1:
#     print("Sichqon o'ldi. Zahar 1-idishda.")
# elif poison == 2:
#     print("Sichqon 2-idishdan ichmoqda...")
#     time.sleep(5)
#     if poison == 2:
#         print("Sichqon o'ldi. Zahar 2-idishda.")
#     else:
#         print("Sichqon tirik. Zahar 3-idishda.")
# else:
#     print("Sichqon 2-idishdan ichmoqda...")
#     time.sleep(5)
#     print("Sichqon tirik. Zahar 3-idishda.")










