
#Set boyifcha alohida masalar


#1-mssol
# fruits = ["olma", "banan", "anor", "olma", "uzum", "banan"]
# my_fruits_set= set(fruits)
# print(my_fruits_set)

#2-msiol
# s = "python dasturlash"
# unique_chars = set(s)

# print("Unikal harflar to‘plami:", unique_chars)

#3-misol

# numbers = {10, 20, 30}
# numbers.add(40)
# numbers.add(20)
# # numbers.discard(20) # agar mavjub bo'sa o'chiradi bo'masa xatolik berrmaydi
# print(numbers)

#4-misol
# letters = {'a', 'b'}
# letters.update(['c', 'd', 'a'])
# print(letters)

#5-misol
# colors = {"qizil", "yashil", "ko'k", "sariq"}
# colors.remove("yashil")
# colors.discard("oq")  #mavjud bo'lmasa hatolik bermaydi
# # colors.remove("oq") # TypeEror hatolik beradi
# print(colors)

#6-misol

# colors = {"qizil", "yashil", "ko'k", "sariq"}
# colors.remove("ko'k")
# colors.discard("oq")  #mavjud bo'lmasa hatolik bermaydi
# print(colors)

#7-misol
# set_a = {1, 2, 3}
# set_b = {3, 4, 5}
# birlashtirilgan = set_a.union(set_b)
# print("Birlashma (union):", birlashtirilgan)
# print("Asl set_a:", set_a)
# print("Asl set_b:", set_b)

#8-masala
# set_a = {1, 2, 3, 4}
# set_b = {3, 4, 5, 6}

# kesishma = set_a.intersection(set_b)

# print("Kesishma (intersection):", kesishma)

#9-misol
# set_a = {1, 2, 3, 4}
# set_b = {3, 4, 5, 6}
# farqi=set_a.difference(set_b)
# print(farqi)

#10-msiol
# set_x = {'a', 'b', 'c', 'd'}
# set_y = {'c', 'd', 'e', 'f'}
# symmetric_difference_set=set_x.symmetric_difference(set_y)
# print(symmetric_difference_set)

#11-msiol
# subset_candidate = {3, 4}
# main_set = {1, 2, 3, 4, 5}

# print("Qism to‘plam:", subset_candidate.issubset(main_set))

#12-misol
# set1 = {1, 3, 5}
# set2 = {2, 4, 6}
# set3 = {5, 7, 9}

# print("set1 va set2 kesishmasi:", set1.isdisjoint(set2))
# print("set1 va set3 kesishmasi:", set1.isdisjoint(set3))

#13-misol
# items = {10, 'salom', True, 3.14}
# ochirilgan = items.pop()

# print("O‘chirilgan element:", ochirilgan)
# print("Qolgan set:", items)

#14-msisol
# original_set = {100, 200, 300}
# copied_set = original_set.copy()

# copied_set.add(400)

# print("Original set:", original_set)
# print("Copied set:", copied_set)

#15-misol
# set_parent = {'x', 'y', 'z', 'w'}
# set_child = {'y', 'z'}

# print("set_parent -> set_child super to‘plam:=>", set_parent.issuperset(set_child))
# print("set_child -> set_parent super to‘plam:=>", set_child.issuperset(set_parent))


#16-misol

# set1 = {10, 20, 30, 40, 50}
# set2 = {40, 50, 60}

# set1.difference_update(set2)
# print("Farqni yangilagandan keyin set1:", set1)
#
#17-misol


# set1 = {10, 20, 30, 40, 50}
# set2 = {40, 50, 60}

# set1.intersection_update(set2)
# print("Kesishmani yangilagandan keyin set1=>", set1)


#17-misol

# set1 = {10, 20, 30, 40, 50}
# set2 = {40, 50, 60}

# set1.symmetric_difference_update(set2)
# print("Simmetrik farqni yangilagandan keyin set1 ning natijasi->", set1)
