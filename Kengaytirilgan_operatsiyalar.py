import pandas as pd
import numpy as np
"""№: 3  Mavzu: Kengaytirilgan operatsiyalar va kam ma'lumotlar bilan ishlash"""

"""Vazifa 1: Yo'qolgan ma'lumotlarni aniqlash"""
data={
    "Ism":['Anna', 'Maksim', 'Irina', 'Oleg'],
    "Yosh":[20, np.nan, 22, 21],
    "Shahar":['Moskva', 'Sankt-Peterburg',"Tyumen", "Kazan"]
    }
df =pd.DataFrame(data)



def Vazifa_1():
    df = pd.DataFrame(data)
    print(df.isnull())

"""Vazifa 2: Yo'qolgan ma'lumotlarni hisoblash"""

def Vazifa_2():
   print(df.isnull().sum())

"""Vazifa 3: Yo'qolgan ma'lumotlarni to'ldirish"""

def Vazifa_3():
    df['Yosh'] = df['Yosh'].fillna(df['Yosh'].mean())
    df['Shahar'] = df['Shahar'].fillna("Noma'lum")
    print(df)

"""Vazifa 4: Ma'lumotlar etishmayotgan qatorlarni olib tashlash"""
def Vaizfa_4():
    drop_row = df.dropna()
    print(drop_row)

"""Vazifa 5: Ma'lumotlarni bo'lim bo'yicha guruhlash"""
def Vazifa_5():
    data = {
        "Bolim": ['Marketing', 'Marketing', 'HR', 'HR', 'IT', 'IT'],
        "Xodim": ['Ivan', 'Olga', 'Elena', 'Maksim', 'Aleksey', 'Dmitriy'],
        "Maosh": [60000, 70000, 50000, 55000, 80000, 75000]

        }
    df = pd.DataFrame(data)
    maosh_summ = df.groupby("Bolim")["Maosh"].sum()
    print(maosh_summ)

"""Vazifa 6: Guruhlash va bir nechta yig'ish funktsiyalari"""

def Vazifa_6():
    data = {
        "Bolim": ['Marketing', 'Marketing', 'HR', 'HR', 'IT', 'IT'],
        "Xodim": ['Ivan', 'Olga', 'Elena', 'Maksim', 'Aleksey', 'Dmitriy'],
        "Maosh": [60000, 70000, 50000, 55000, 80000, 75000]

        }
    df = pd.DataFrame(data)
    maosh= df.groupby("Bolim")["Maosh"]
    print("YIGINDI",maosh.sum())
    print("O'RTACHA",maosh.mean())
    print("ENG KO'P ISH XAQQI",maosh.max())

"""Vazifa 7: Bir nechta ustunlar bo'yicha guruhlash"""
def Vazifa_7():
    data = {
        "Bolim": ['Marketing', 'Marketing', 'HR', 'HR', 'IT', 'IT'],
        "Xodim": ['Ivan', 'Olga', 'Elena', 'Maksim', 'Aleksey', 'Dmitriy'],
        "Maosh": [60000, 70000, 50000, 55000, 80000, 75000]

        }
    df = pd.DataFrame(data)
    df["Ishga qabul qilingan yil"] = [2015, 2018, 2020, 2019, 2017, 2016]

    print(df)
    guruh_ish  = df.groupby(["Bolim", "Ishga qabul qilingan yil"])["Maosh"].mean()

    print(guruh_ish)

"""Vazifa 8: Ikki DataFramni birlashtirish"""
def Vazifa_8():
    df_products = pd.DataFrame({
        "ProductID": [101, 102, 103, 104, 105],
        "Name": ["Olma", "Banan", "Apelsin", "Uzum", "Tarvuz"]
    })

    df_prices = pd.DataFrame({
        "ProductID": [101, 102, 103, 104, 105],
        "Price": [5000, 6000, 5500, 7000, 8000]
    })
    df = pd.merge(df_products, df_prices, on="ProductID")
    print(df)

"""Vazifa 9: Tashqi qo'shilish"""
def Vazifa_9():
    df_products = pd.DataFrame({
        "ProductID": [101, 102, 103, 104, 105],
        "Name": ["Olma", "Banan", "Apelsin", "Uzum", "Tarvuz"]
    })

    df_prices = pd.DataFrame({
        "ProductID": [101, 102, 103, 104, 105],
        "Price": [5000, 6000, 5500, 7000, 8000]
    })
    df = pd.merge(df_products, df_prices, on="ProductID")
    joined_df = pd.merge(df_products, df_prices, on='MahsulotID', how='outer')


    print(joined_df)

    # Etishmayotgan qiymatlarni qanday boshqarish:
 
    print(joined_df[joined_df.isnull().any(axis=1)])

"""Vazifa 10: Bir nechta ustunlar yordamida qo'shiling"""

def Vazofa_10():
    df_employees = pd.DataFrame({
        "EmployerID": [1, 2, 3, 4],
        "Ism": ["Ali", "Laylo", "Javlon", "Sevinch"],
        "Bolim": ["IT", "Marketing", "HR", "IT"]
    })

    df_projects = pd.DataFrame({
        "EmployerID": [1, 2, 3, 4, 2],
        "Loyiha nomi": ["CRM tizimi", "Reklama kampaniyasi", "Xodimlar baholash", "Tizim modernizatsiyasi", "Bozor tahlili"],
        "Boshlanish sanasi": ["2023-01-15", "2023-02-01", "2023-03-10", "2023-04-20", "2023-05-01"]
    })

    join_employer_id = pd.merge (df_employees,df_projects, on='EmployerID')
    print(join_employer_id)