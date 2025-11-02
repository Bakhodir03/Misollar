#1-misol
# ism = input("Iltimos, ismingizni kiriting: ")
# name=ism.title()
# print("Salom",name )
# print(f"Salom\t{name}")

# 2-misol

# son1 = int(input("1-sonni kiriting:="))
# son2 = int(input("2-sonni kiriting:="))
# son3 = int(input("3-sonni kiriting:="))
# yigindisi = son1+son2+son3
# print(f"uchta sonning yig'indisi=>{yigindisi}")


import math

# 3-miol
# xonanig_uzunlik=float(input("Xonaning uzunligini kiriting:="))
# xonanig_kenglik=float(input("Xonaning kengligini kiriting:="))
#
# xonanig_maydon = xonanig_uzunlik * xonanig_kenglik
# print(f"Xonaning maydoni:=>{xonanig_maydon}")

#4-savol yoq ekan
#5-misol

#---------------------------------------------------------
# C= float(input("Xaroratni selsiyda kiriting:=>"))
# Fahrenheit = C*9/5+32
# print(f"Farengeyt bo'yicha harorat: {Fahrenheit:.2f}°F")
# print(f"{C:.1f}\tC={Fahrenheit:.1f}°F")
#6-misol

# km = float(input("Kilometrni kiriting:=>"))
# miles = km*0.621371
# print(f"{km} kilometr ≈ {miles:.2f} milya")
#7-misol

# a = int(input("a sonini kiriting: "))
# b = int(input("b sonini kiriting: "))
#
# print(f"Yig'indisi:=>\t{a+b}")
# print(f"Farqi:=>\t{a-b}")
# print(f"Ko'paytmasi:=>\t{a*b}")
# print(f"Bo'linmasi:=>\t{a/b}")
# print(f"Qoldiq:=>\t{a%b}")
# print(f"Darajasi:=>\t{math.pow(a,b)}")
#-----------------------------------------------------
# n = int(input("Raqamni kiriting:=>"))
# print(f"Keyingi raqam:\t{n+1}")
# print(f"Oldingi raqam:\t{n - 1}")

#8-misol

#--------------------------------------------------------------------------------------
# print(f"""Twinkle, twinkle, little star,
# \tHow I wonder what you are!
# \t\tUp above the world so high,
# \t\tLike a diamond in the sky.
# Twinkle, twinkle, little star,
# \tHow I wonder what you are""")
#------------------------------------
# jami_pul=1000
# miqdori=3
# narxi=450
#
# print(f"Menda {jami_pul} dollar bor, shuning uchun men "
#       f"{narxi} dollarga {miqdori} ta futbol to'pini sotib olaman.")
#9-misol

# olma_soni =int(input("Olmalar sonini kiriting:=>"))
# oquvchilar_soni=int(input("Maktab o'quvchilari sonini kiriting:=>"))
#
# har_biriga=olma_soni//oquvchilar_soni
# qoldiq = olma_soni % oquvchilar_soni
#
# print(f"Har bir o‘quvchi {har_biriga} ta olma oladi.")
# print(f"Savatda {qoldiq} ta olma qoladi.")

#--------------------------------------------

# vazn = float(input("Vazningizni kilogrammda kiriting:=>"))
# boy = float(input("Bo'yingizni metrda kiriting:=>"))
#
# bmi = vazn / (math.pow(boy,2))
# if bmi < 18.5:
#     holat = "Ozginasiz"
# elif 18.5 <= bmi < 25:
#     holat = "Normal vazn"
# elif 25 <= bmi < 30:
#     holat = "Ortiqcha vazn"
# else:
#     holat = "Semizlik (Obesity)"
#
# print(f"Sizning BMI: {bmi:.2f}")
# print(f"Salomatlik holatingiz: {holat}")

#10-misol
# n=int(input("Raqam kiriting:=>"))
# yigindi =n*(n - 1)//2
# print(f"1 dan {n} gacha bo‘lgan sonlar yig‘indisi:=>{yigindi}")
#11-misol
# yil = int(input("Yilni kiriting: "))
#
# a=yil%19
# b=yil//100
# c=yil%100
# d=b//4
# e=b%4
# f=(b+8)// 25
# g=(b-f+1)//3
# h=(19*a+b-d-g+15)%30
# i=c // 4
# k=c % 4
# l=(32+2*e+2*i-h-k)%7
# m=(a+11*h+22*l)//451
# oy=(h+l-7*m+114)//11
# kun=((h+l-7*m+114)%31)+1
# if oy == 3:
#     oy_nomi = "Mart"
# else:
#     oy_nomi = "Aprel"
# print(f"{yil}-yilda Pasxa bayrami {kun} {oy_nomi} sanasiga to‘g‘ri keladi.")
