import pandas as pd
"""№: 2  Mavzu: Pandas va asosiy operatsiyalarga kirish"""

"""1-topshiriq: Pandasni o'rnatish"""
# print(pd.__version__) #2.2.3

"""2-topshiriq: Series o'rnatish"""
# arr = pd.Series([5, 10, 15, 20, 25], 
#                 index=["A", "B", "C", "D", "E"])
# print(arr)

"""3-topshiriq: Ketma-ket indekslash"""

# arr = pd.Series([5, 10, 15, 20, 25], 
#                 index=["A", "B", "C", "D", "E"])
# print(arr["C"])
# arr["B"]=50
# print(arr)

"""4-topshiriq: DataFrame yaratish"""
import pandas as pd


# data = {
#     "Ism": ['Anna', 'Maksim', 'Irina', 'Oleg'],
#     "Yoshi": [19, 22, 20, 21],
#     "Bal": [85, 90, 88, 92]
# }

# df = pd.DataFrame(data)

# print(df)

"""5-topshiriq: CSV dan ma'lumotlarni o'qish"""

# data= pd.read_csv("mahsulotlar_200.csv")
# df= pd.DataFrame(data)
# print(df.head(5))

"""6-topshiriq: Ma’lumotlarni filtrlash"""

# data = {
#     "Ism": ['Anna', 'Maksim', 'Irina', 'Oleg'],
#     "Yoshi": [19, 22, 20, 21],
#     "Bal": [85, 90, 88, 92]
# }
# df = pd.DataFrame(data)

# yuqori_ballar = df[df["Bal"] > 85]
# print(yuqori_ballar)

"""7-topshiriq: Ustunlarni tanlash"""

# data = {
#     "Ism": ['Anna', 'Maksim', 'Irina', 'Oleg'],
#     "Yoshi": [19, 22, 20, 21],
#     "Bal": [85, 90, 88, 92]
# }
# df = pd.DataFrame(data)

# print(df["Ism"])

"""8-topshiriq: Ma’lumotlarni saralash"""

# data = {
#     "Ism": ['Anna', 'Maksim', 'Irina', 'Oleg'],
#     "Yoshi": [19, 22, 20, 21],
#     "Bal": [85, 90, 88, 92]
# }
# df = pd.DataFrame(data)

# df_sorted = df.sort_values(by="Yoshi")

# print(df_sorted)

"""9-topshiriq: Ustunlarni qo'shish va o'chirish"""


data = {
    "Ism": ['Anna', 'Maksim', 'Irina', 'Oleg'],
    "Yoshi": [19, 22, 20, 21],
    "Bal": [85, 90, 88, 92]
}
df = pd.DataFrame(data)

df["Shahar"] = ['Moskva', 'Sankt-Peterburg', 'Qozon', 'Novosibirsk']

# print(df)

"""10-topshiriq: Jadvallarni birlashtirish"""


# df_products = pd.DataFrame({
#     "ProductID": [101, 102, 103, 104, 105],
#     "Name": ["Olma", "Banan", "Apelsin", "Uzum", "Tarvuz"]
# })

# df_prices = pd.DataFrame({
#     "ProductID": [101, 102, 103, 104, 105],
#     "Price": [5000, 6000, 5500, 7000, 8000]
# })

# df = pd.merge(df_products, df_prices, on="ProductID")
# print(df)