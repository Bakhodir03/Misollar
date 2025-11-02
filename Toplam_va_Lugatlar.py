# Toplam va lug'atlar
# 7-vazifa
import math

# 1-misol
# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7, 8}
# print(A)
# print(B)
#
# union = A | B
# print("A ∪ B =", union) # ikkala to‘plamdagi barcha elementlar:
#
# intersection = A & B
# print("A ∩ B =", intersection) #kesishma
#
# sym_diff = A ^ B
# print("A △ B =", sym_diff)
#
# diff_A_B = A - B
# print("A - B =", diff_A_B)
#
# diff_B_A = B - A
# print("B - A =", diff_B_A)
#
#
# # Element qo‘shish
# A.add(10)
# print("A ga 10 qo‘shildi:", A)
#
# # Element o‘chirish
# B.discard(7)
# print("B dan 7 o‘chirildi:", B)

# 2-misol
# a = input("1-to‘plam elementlarini vergul bilan ajratib kiriting=>")
# b = input("2-to‘plam elementlarini vergul bilan ajratib kiriting=>")
#
# # To‘plamga o'tkazakkdi
# a = set(map(int, a.split(',')))
# b = set(map(int, b.split(',')))
#
# print("To'plam elementlaaarini  vergul bilan kiriting: ya'niy=> (,)")
# print("A=>", a)
# print("B=>", b)

# 3-misol
# fruit={"apple", "banana", "pineapple","pear","berry","peacch"}
# verdue={"cherry","resberry","srawberry","berry","banana"}

# print(F"Birlashma=>{fruit|verdue}")

# print(F"Kesishma=>{fruit&verdue}")

# print(F"Farqi=>{fruit-verdue}")

# print(F"Nosimmetrik farqi=>{fruit^verdue}")

# 3-misol
# fruits={"apple", "banana", "pineapple","pear","berry","peach","grape","kiwi"}

# fruits.add("kiwi")

# fruits.remove("banana")

# fruits.discard("grape")

# print(fruits)

# 4-misol
# cities = {'Moscow': (550, 370),'London': (510, 510),'Paris': (480, 480),}
# def distance(coord1, coord2):
#     return ((coord1[0] - coord2[0])**2 + (coord1[1] - coord2[1])**2)**0.5
# moscow = cities['Moscow']
# london = cities['London']
# paris = cities['Paris']
# distances = {
#     'Moscow-London': distance(moscow, london),
#     'Moscow-Paris': distance(moscow, paris),
#     'London-Paris': distance(london, paris),
# }

# for key, value in distances.items():
#     print(f"{key} orasidagi masofa: {value:.3f}")

# 5-misol
# numbers = {"son1": 21, "son2": 32, "son3": 34, "so4": 67, "son5": 87}

# for v in numbers.values():
#     print(v)

# total = sum(numbers.values())
# average = total / len(numbers)

# print("Yig‘indi:", total)
# print("O‘rtacha:", average)

# 6-misol
# student_num = int(input("Talabalar sonini kiriting:=> "))
# rating = {}

# for i in range(1, student_num + 1):
#     key = input(f"{i}-talabaning ismini kiriting:=> ").title()
#     value = int(input(f"{key}-talabaning bahosini kiriting:=> "))
#     rating[key] = value

# print("\nTalabalar reytingi:")
# print(rating)

# print(F"O'rtacah sinfbahosi={sum(rating.values()) / len(rating):.2f}")
# print(F"maksimal bahosi={max(rating.values())}")
# print(F"minimal bahosi={min(rating.values())}")

# 7-misol
# hafta_kunlari = {}

# for i in range(1,8):
#     key = input(f"{i}-haftaning  kuninin kiriting:=>").title()
#     value = input(f"{key}-kunda rejalashtirlgan tadbirni kiriting=>")
#     hafta_kunlari[key] = value

# print(hafta_kunlari)

# print("\n Haftalik Faoliyat Jadvali:")
# for kun, tadbir in hafta_kunlari.items():
#     print(f"{kun}: {tadbir}")

# sorov_kuni = input("\nQaysi kun uchun jadvalni ko‘rmoqchisiz? ").title()

# if sorov_kuni in hafta_kunlari:
#     print(f"{sorov_kuni} kuni tadbir: {hafta_jadvali[sorov_kuni]}")
# else:
#     print(f"{sorov_kuni} kuni uchun jadval topilmadi.")


# 8-misol

# n = int(input("son kiriting  n="))
# dic = {}
# for i in range(1,n+1):
#     key=i
#     value = math.pow(i,2)
#     dic[key] = int(value)
# print(dic)

# 9-misol
# kalitlar = ['ism', 'yosh', 'kasb']
# qiymatlar = ['Ali', 23, 'Dasturchi']

# birlashgan_lugat = dict(zip(kalitlar, qiymatlar))

# print("Kalit-qiymat lug‘ati:")
# print(birlashgan_lugat)


# 10-misol
# a = {'a': 1, 'b': 2}
# b = {'c': 3, 'd': 4}

# c = {**a, **b}

# print("Birlashtirilgan lug‘at:")
# print(c)


