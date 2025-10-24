from tkinter.font import names

import pandas as pn

# employee = {
#     'Name' : ["Name1", "Name2", "Name3"],
#     'ID' : [0, 1, 2],
#     'Salary' : [100, 200, 300],
#     'Address' : ["Lviv", "IF", "Kalush"]
# }
#
# myDT = pn.DataFrame(employee)
# print(myDT)
# print(myDT.head(1))
# print(myDT.tail(1))
# print(myDT.describe())
# print(myDT.info())
# print(myDT["Salary"].values)
# print(myDT[['Name', 'ID']])
# print(myDT['Salary'].mean())

# students = {
#     'Name' : ["Tom", "Bob", "Sam", "Alan"],
#     'Age' : [18, 21, 34, 30],
#     'Group' : ["A241", "B412", "C311", "B412"],
#     'Average' : [94, 87, 62, 71]
# }
# myST = pn.DataFrame(students)
# print(myST.head())
# print(myST.info())
# # count = 0
# # print("Enter count of students")
# # count = int(input())
# # for i in range(count):
# #     print("Enter name:")
# #     name = input()
# #     print("Enter age:")
# #     age = input()
# #     print("Enter group:")
# #     group = input()
# #     print("Enter average:")
# #     average = input()
# #     students['Name'].append(name)
# #     students['Age'].append(age)
# #     students['Group'].append(group)
# #     students['Average'].append(average)
# #
# # myST = pn.DataFrame(students)
# print(myST)
#
# print("Average more 70")
# more70 = myST['Average'] > 70
# print(more70)
# print("Average student age")
# average_age = myST['Age'].mean()
# print(average_age)
# print(myST[(myST['Age'] == myST['Age'].max()) & (myST['Average'] == myST['Average'].max())])

# students = {
#     'Name' : ["Tom", "Bob", "Sam", "Alan"],
#     'Age' : [18, 21, 34, 30],
#     'Group' : ["A241", "B412", "C311", "B412"],
#     'Average' : [94, 87, 62, 71]
# }
# sDT = pn.DataFrame(students)
#
# sDT.to_csv("students.csv", index=False, encoding='utf-8', columns=['Name','Age','Group','Average'])
# reader = pn.read_csv("students.csv")
# print("Students.csv - is created successfully.")
# print(reader)
#
# new_students = (sDT[sDT['Average'] > 70])
# print(new_students)
# new_sDT = pn.DataFrame(new_students)
# new_sDT.to_csv("students.csv", index=False, encoding='utf-8', columns=['Name','Age','Group','Average'])
# print("New_students.csv - is created successfully.")
#
# sDT["Scholarship"] =[
#     "Yas" if grade > 70 else "No"
#     for grade in sDT["Average"]
# ]
# stp_students = (sDT[sDT['Scholarship'] == 'Yas'])
# std_DF = pn.DataFrame(stp_students)
# std_DF.to_csv("std_students.csv", index=False, encoding='utf-8', columns=['Name','Age','Group','Average', 'Scholarship'])
# std_DF_reader = pn.read_csv("std_students.csv")
# print(std_DF_reader)
# print("std_students.csv - is created successfully.")

# class students:
#     def __init__(self, name, age, group, rating):
#         self.name = name
#         self.age = age
#         self.group = group
#         self.rating = rating
#         self.status = self.checkStatus()
#
#     def checkStatus(self):
#         if self.rating >= 70:
#             return "Yas"
#         else:
#             return "No"
#     def PrintInfo(self):
#         print(f"Name: {self.name}, Age: {self.age}, Grope: {self.group}, Rating: {self.rating}, Scholarship: {self.status}")
#
#
# s1 = students("Tom", 25, "A412", 74)
# s2 = students("Bob", 32, "A412", 84)
# s3 = students("Sam", 35, "C313", 88)
# s4 = students("John", 21, "B412", 64)
# s5 = students("Maik", 18, "A112", 66)
#
# student_list = [s1, s2, s3, s4, s5]
#
# date = [{
#     'Name': s.name,
#     'Age': s.age,
#     'Groupe': s.group,
#     'Rating': s.rating,
#     'Scholarsip': s.status}
# for s in student_list]
#
# df = pn.DataFrame(date)
# df.to_csv("class_students.csv", index=False, encoding='utf-8')
# print("class_students.csv has been created")
# df_reader = pn.read_csv("class_students.csv")
# print(df_reader)


