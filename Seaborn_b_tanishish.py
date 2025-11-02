import numpy as np
"""№: 1 Mavzu: Murakkab operatsiyalar va NumPy-da matritsalar bilan ishlash"""

"""Yo'qolgan ma'lumotlarni qayta ishlash"""

# arr = [1, 2, np.nan, 4, np.nan, 6]
# print(arr)

# arr_filled_mean = np.where(np.isnan(arr),np.nanmean(arr), arr)
# print(arr_filled_mean)

"""Maskalar bilan ishlash"""

# arr  = np.array([5, 10, 15, 20, 25])
# # mask = arr>12
# # arr[mask]+=10
# # print(arr)

# maks_arr = np.where( arr>12, arr+10,arr)
# print(maks_arr)

"""Matritsalarni ko'paytirish"""

# A = np.random.randint(1, 10, size=(2, 22))  
# B = np.random.randint(1, 10, size=(22, 2))  

# C = np.dot(A, B)   #2x2
# print("A\n", A)
# print("B\n", B)
# print("A * B:\n", C)

# A = np.array([[1, 2], [3, 4]])  # 2x2
# B = np.array([[5, 6], [7, 8]])  # 2x2

# C = np.dot(A, B)  
# print("A * B\n", C)


"""Teskari matritsa va determinant"""
# arr_2x22 = np.random.randint(1, 10, size=(2, 22))  
# arr_22x2= np.random.randint(1, 10, size=(22, 2))  
# C = [[4, 7], [2, 6]]

# revers_arr_2x22 =  np.linalg.inv(arr_2x22)
# revers_arr_22x2 =  np.linalg.inv(arr_22x2)
# reverse_C = np.linalg.inv(C)
# determinatni hisoblash
# determinant_revers_2x22 = np.det(revers_arr_2x22)
# determinant_revers_22x2 = np.det(revers_arr_22x2)
# detrminant_revers_C= np.det(reverse_C)

# print(arr_2x22)
# print(revers_arr_2x22)
# print(revers_arr_22x2)
# print(reverse_C)
# # determinantlarni chiqarish
# print(determinant_revers_2x22)
# print(determinant_revers_22x2)
# print(detrminant_revers_C)

"""Xususiy qiymatlar va vektorlar"""
# D = [[1, 2], [2, 1]]
# xos_qiymatlar, xos_vektorlar = np.linalg.eig(D)
# print(xos_qiymatlar)
# print(xos_vektorlar)

"""Massivni qayta shakllantirish"""

# arr  = np.arange(1,13)

# print(arr)
# print(arr.reshape(3,4))
# print(arr.reshape(4,3))
# print(arr.reshape(1,12))

"""Ajratishlar bilan ishlash (massivlar)"""

# arr  = np.array([1, 2, 3])
# arr_2d = arr[np.newaxis, :]
# arr_back_1d = arr_2d.flatten()
# print(arr)
# print(arr_2d)
# print(arr_back_1d)


"""Tasodifiy raqamlarni yaratish"""

# arr = np.random.uniform(0, 1, size=10)
# valid = np.all((arr >= 0) & (arr <= 1))
# print(arr)
# print(valid)

"""Oddiy taqsimotdan tasodifiy raqamlar"""

# arr = np.random.normal(loc=0, scale=1, size=1000)
# print(arr)
# print(arr.mean())
# print(arr.std())

"""Tasodifiy sonlar generatorini tuzatish"""
# import numpy as np

# np.random.seed(10)

# random_numbers_1 = np.random.random(5)
# print("1-si", random_numbers_1)

# np.random.seed(10)
# random_numbers_2 = np.random.random(5)
# print("2-si:", random_numbers_2)





