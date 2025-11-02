##Python-da ma'lumotlar tuzilmalari (ro'yxatlar va kortejlar).
import math
from random import randint
#1-masala

# lst = []
# for i in range(1, 6):
#     lst.append(i)
# print(lst)

#2-misol
# a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
# kichina_5 = []
# katta_5 =[]
# for i in a:
#     if i<=5:
#         kichina_5.append(i)
#     else:
#         katta_5.append(i)
# print("5 dan kichkinlari",kichina_5)
# print("5 dan kattalar ,",katta_5)

#3-msiol

# numbers = [1, 2, 3, 4, 5, 6, 7]
# kv_numbers = []
# for i in numbers:
#     kv_numbers.append(int(math.pow(i,2)))
# print(kv_numbers)

#4-misol
# words = input("Bo'sh joy bilan ajratilgan so'zlarni kiriting: ").split()
# saralangan_s = []  # takrorlanmagan so'zlarni saqlash uchun ro'yxat
#
# for word in words:
#     if word not in saralangan_s:
#         saralangan_s.append(word)

# print(saralangan_s)

#5-misol
# numbers = [386, 462, 47, 418, 907, 344, 236, 375,
#            823, 566, 597, 978, 328, 615, 953, 345, 399,
#            162, 758, 219, 918, 237, 412, 566, 826, 248,
#            866, 950, 626, 949, 687, 217, 815, 67, 104,
#            58, 512, 24, 892, 894, 767, 553, 81, 379,
#            843, 831, 445, 742, 717, 958,743, 527]

# for number in numbers:
#     if number == 815:
#         break  # 815 ga teng bo‘lsa toxdaydi
#     if number % 2 == 0:
#         print(number)

#6-misol
# n = int(input("Birinchi musbat sonni kiriting:n="))
# m = int(input("Ikkinchi musbat sonni kiriting:m="))
#
# d = min(n, m)
#
# while d > 0:
#     if n % d == 0 and m % d == 0:
#         break
#     d -= 1
#
# print(f"{n} va {m} sonlarining eng katta umumiy bo‘luvchisi:=>d={d}")



#7-misol
# n = int(input("n="))
# for i in range(1, n+1):
#     for j in range(i):
#         print(i , end=" ")
#     print()

#8-misol


#
# r = randint(1, 100)
# while True:
#     guess = int(input("1 dan 100 gacha sonni taxmin qiling: "))
#
#     if guess == r:
#         print("To‘g‘ri topdingiz!")
#         break
#     elif guess < r:
#         print("Yashirin raqam bundan katta.")
#     else:
#         print("Yashirin raqam bundan kichik.")

#9-misol

# numbers = [12, 75, 150, 180, 145, 525, 50]
#
# for num in numbers:
#     if num > 500:
#         break
#     if num > 150:
#         continue
#     if num % 5 == 0:
#         print(num)

