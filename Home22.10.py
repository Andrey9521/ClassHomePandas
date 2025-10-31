# import random
# import pandas as pd
#
#
# towns = ["Kiev", "Sumy", "Kharkiv", "Lviv", "Odessa"]
#
# class Human:
#     def __init__(self,name,surname, age, phone):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.phone = phone
#         self.town = random.choice(towns)
#
#     def randomTown(self):
#         self.town = random.choice(towns)
#         return self.town
#
#     def printTown(self):
#         print(f"Name: {self.name}, Surname: {self.surname}, Age: {self.age}, Town: {self.town}, Phone: {self.phone}")
#
# pip = Human("Andrey", "Baranetz", 30, "0952536207")
# p1 = Human("Tom", "Soer", 25, "0931112233")
# p2 = Human("Anna", "Petrenko", 28, "0679876543")
# p3 = Human("Ivan", "Koval", 35, "0501234567")
# p4 = Human("Olga", "Tkachenko", 22, "0997654321")
# p5 = Human("Dmytro", "Bondarenko", 40, "0685556677")
#
# listPeople = [p1, p2, p3, p4, p5]
#
# date = [{
#     'Name': p.name,
#     'Surname': p.surname,
#     'Age': p.age,
#     'Town': p.town,
#     'Phone': p.phone
# } for p in listPeople]
#
# df = pd.DataFrame(date)
# df.to_csv("Human.csv", index=False, encoding='utf-8')
# print(df)
# df_reader = pd.read_csv("Human.csv")
# print(df_reader.head(3))


