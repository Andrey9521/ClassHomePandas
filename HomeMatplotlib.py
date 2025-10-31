import numpy as np
import matplotlib.pyplot as pl

class StudentActivity:
    def __init__(self, name):
        self.name = name
        self.grades = []
        self.attendance = []
        self.extracurricular = {}

    def addGradeMonth(self, grades_list):
        self.grades.append(grades_list)

    def addAttendance(self, attendance):
        self.attendance.append(attendance)

    def addExtracurric(self, extracurricular):
        for activity, count in extracurricular.items():
            if activity in self.extracurricular:
                self.extracurricular[activity] += count
            else:
                self.extracurricular[activity] = count

    def combineChart(self):
        months = np.arange(1, len(self.grades) + 1)
        avg_grades = [np.mean(month) if month else 0 for month in self.grades]
        attendance = self.attendance

        if len(months) != len(attendance):
            print("Кількість місяців у оцінках і відвідуваності не збігається.")
            return

        fig, ax1 = pl.subplots(figsize=(10, 6))


        ax1.bar(months, attendance, color='cornflowerblue', label='Відвідуваність')
        ax1.set_xlabel('Місяць')
        ax1.set_ylabel('Відвідуваність', color='cornflowerblue')
        ax1.tick_params(axis='y', labelcolor='cornflowerblue')


        ax2 = ax1.twinx()
        ax2.plot(months, avg_grades, color='darkgreen', marker='o', label='Середня оцінка')
        ax2.set_ylabel('Середня оцінка', color='darkgreen')
        ax2.tick_params(axis='y', labelcolor='darkgreen')


        if self.extracurricular:
            colors = pl.cm.tab10(np.linspace(0, 1, len(self.extracurricular)))
            for i, (activity, count) in enumerate(self.extracurricular.items()):
                ax2.scatter(len(months) + i + 1, count, color=colors[i], s=100, label=f"{activity}")

        fig.legend(loc='upper left', bbox_to_anchor=(0.1, 0.9))
        pl.title(f"Аналіз активності студента: {self.name}")
        pl.tight_layout()
        pl.show()

    def calculateBonus(self, group_avg_attendance):
        bonus = sum(self.extracurricular.values())
        for att in self.attendance:
            if att > group_avg_attendance:
                bonus += 0.5 * (att - group_avg_attendance)
        return round(bonus, 2)




student = StudentActivity("Андрій")

student.addGradeMonth([10, 11, 12])
student.addAttendance(18)

student.addGradeMonth([9, 10])
student.addAttendance(20)

student.addGradeMonth([8, 9, 10, 11])
student.addAttendance(22)

student.addExtracurric({
    "Футбол": 2,
    "Олімпіада": 1,
    "Волонтерство": 3
})

student.combineChart()

bonus = student.calculateBonus(group_avg_attendance=18)
print(f"Бонусні бали студента: {bonus}")
