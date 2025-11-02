import numpy as np
import random
# NumPy va asosiy operatsiyalarga kirish
""" Massivlarni yaratish"""

# arr_3x33 = np.tile(np.arange(1, 10), (3, 33 // 9 + 1))[:, :33]
# print(arr_3x33)
# arr_33x3 = np.tile(np.arange(1, 10), (33, 3 // 9 + 1))[:, :3] # 1 2,3 bo'ladi
# print(arr_33x3)

"""Indekslash va kesish"""

# arr  = np.arange(2,22,2) #22 kirmaydi 20 chiqadi
# print(arr)
# arr_2  = np.linspace(0,1,10)
# print(arr_2)

""" nollar() va ones() usullari"""

# arr_2x32 = np.zeros((2,32))
# print(arr_2x32)
# arr_32x2 = np.zeros((32,2))
# print(arr_32x2)
# arr_5 = np.ones(5)
# print(arr_5)

"""Indekslash va kesish"""

# arr = np.array([10, 20, 30, 40, 50])
# print(arr[1:3])   #20 va 30 chiqadi

"""Arifmetik amallar"""

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# arr_addision = a + b
# print(arr_addision)
# arr_increase = a * b
# print(arr_increase)

"""Agregat funktsiyalari"""

# arr = np.array([5, 10, 15, 20, 25])
# print(arr.sum())
# print(arr.mean())
# print(arr.max())
# print(arr.min())

"""random() usuli"""

# arr1 = np.random.rand(3, 33)   
# print("3x33",arr1)  
# arr2 = np.random.rand(33, 3) 
# print("\n33x3",arr2)