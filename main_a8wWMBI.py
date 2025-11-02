import math

#19-masala

number = int(input("Son kiriting:=> "))

umumiy_yigndi = 0
while number:
    oxirgi = number % 10
    umumiy_yigndi+= math.pow(oxirgi,3)
    number //= 10

print("Raqamlar kublari yig‘indisi:", umumiy_yigndi)
