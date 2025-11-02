#  Ro'yxatlar bilan ishlash (Asosiy amallar)
#1-misol
# lst = [10, 25, 30, 45, 50]
# print(sum(lst))
# print(len(lst))
# print(sum(lst) / (len(lst)))
from itertools import count

#2-mislol

# names = ['Sanjar' , 'Jamshid' , 'Elchin' , 'Alijon' , 'Mirziyo']
# names.append('Asadbek')
# names.insert(2,"Samandar")
# del_name=names.pop(1)
# print(del_name)
# names.remove('Elchin')
# print(names)

#3-misol

# bal = [87, 95, 72, 88, 95, 72, 65, 88, 95]
# print(bal.sort())
# print(bal.count(95))
# print(min(bal))
# print(max(bal))

#4-misol

# sentence = input("Biror gap kiriting:=>")
# print(sentence.split())
# print(f"sentenceda {len(sentence.split())} ta so\'z bor")

#5-misol

# lst = ['Men', 'Python', 'dasturlash', 'tilini', 'o\'rganmoqdaman']
# print(" ".join(lst))

#6-misol

# mevalar = ["olma", "nok", "shaftoli", "banan", "uzum"]
# meva = input("Meva nomini kiriting:=>")
# if meva in mevalar:
#     print("Bu meva bizda bor")
# else:
#     print("Afsuski, bu meva bizda yo'q")

#7-misol
# koordinata = (41.2995, 69.2401)
# print("Koordinata", koordinata)
"""kartekni qiymatinni o'zgaritib bo'lmaydi. Chunki  Statik bo'ladi. O'gatirsa "TypeError" xatolik beradi"""

#8-misol

# number = input("Vergul bilan ajrtib raqamlar kiriting:=>")
# lst = number.split(",")
# print(lst)
# bosh_list=[]
# for  son in lst:
#     bosh_list.append(int(son))
# print("Eng katta qiymati",max(bosh_list))
# print("Yig'indisi",sum(bosh_list))
# bosh_list.sort()
# print("Saralangan list",bosh_list)
# print(f"Yuqoridagi raqamlardan tashkil topgan list: {bosh_list}")



