#Umumiy masalalar 1
#1-misol

# ism = input("Ismingizni kiriting:->").capitalize()
# yil = input("Tug'ilgan yilingizni kiriting:->")
#
# try:
#     yil = int(yil)
#     yosh = 2025 - yil
#     print(f"Salom, {ism}. Siz taxminan {yosh} yoshdasiz.")
# except:
#     print("Kiritilgan ma'lumotlar noto'g'ri.")

#2-misol

# number_1  = float(input("Son kiriting:->"))
# number_2  = float(input("Son kiriting:->"))
# amal = input("Matematik amal kiriting:(+, -, *, /)->")
#
# if amal=="+":
#     print(number_1 + number_2)
# elif amal=="-":
#     print(number_1 - number_2)
# elif amal == "/":
#     print(number_1 / number_2)
# elif amal=="*":
#     print(number_1 * number_2)
# else:
#     print("Faqat matematik amal kiriting:")

#3-misol

# sentense = input("Gap kiriting:->").lower()
# lst = sentense.split(",")
#
# unique_words= set(lst)
# print("Unikal so'zlar",unique_words)
# print("Unikal so'zlar soni",len(unique_words))
# print("Umumiy so'zlar soni",lst)

#4-misol

# grades = {
#     "matematika": 85,
#     "fizika": 92,
#     "ona_tili": 78,
#     "informatika": 95
# }
#
# baholar = list(grades.values())
#
# fan = input("Yangi fan nomini kiriting: ").lower()
# baho = int(input(f"{fan} fanidan bahoni kiriting: "))
#
# grades[fan] = baho
#
# print(baholar)
#
# ortacha = sum(baholar) / len(baholar)
# print("O'rtacha baho:", ortacha)
#
# eng_yuqori = max(baholar)
# eng_past = min(baholar)
# print("Eng yuqori baho:", eng_yuqori)
# print("Eng past baho:", eng_past)
#
# print("Yangilangan baholar:", grades)

#5-misol

# in_stock = {"Alximik", "Urush va Tinchlik", "Choliqushi", "O'tkan Kunlar", "Shaytanat"}
# new_arrivals = {"Harry Potter", "Alximik", "Yulduzli Tunlar", "Choliqushi"}
# on_sale = {"Urush va Tinchlik", "O'tkan Kunlar", "Diqqat"}
#
# all_books = in_stock.union(new_arrivals)
# print("Barcha kitoblar:", all_books)
#
# new_and_existing = in_stock.intersection(new_arrivals)
# print(new_and_existing)
#
# only_old_books = in_stock.difference(new_arrivals)
# print(only_old_books)
#
# not_on_sale = all_books.difference(on_sale)
# print(not_on_sale)

#6-misol
english_speakers = {"Ali", "Vali", "Hasan", "Salim"}
german_speakers = {"Hasan", "Komil", "Salim", "Nodir"}

symmetric_language = english_speakers.symmetric_difference(german_speakers)
print("Faqat bitta tilni biladiganlar:",symmetric_language)

two_language = english_speakers.intersection(german_speakers)
print("Ikkala tilni ham biladiganlar=>",two_language)

one_language = english_speakers.union(german_speakers)
print("Kamida bitta tilni biladiganlar",one_language)
print("Soni ",len(one_language))

name = input("Ismingizni kiriting:").capitalize()

if name in english_speakers and name in german_speakers:
    print(f"{name} ikkala tilni ham biladi.")
elif name in english_speakers:
    print(f"{name} faqat Ingliz tilini biladi.")
elif name in german_speakers:
    print(f"{name} faqat Nemis tilini biladi.")
else:
    print(f"{name} hech qaysi tilni bilmaydi.")












