# TODO здесь писать код
class Student:

    def __init__(self, fi, group, grade):
        self.fi = fi
        self.group = group
        self.grade = grade

    def average_score(self):
        scor = len(self.grade)
        nums = sum(self.grade)
        average = nums / scor
        return average

    def my_sorted(self):
        grades = self.grade[:]
        n = len(grades)
        for i in range(n):
            for j in range(n - 1 - i):
                if grades[j] < grades[j + 1]:
                    grades[j], grades[j + 1] = grades[j + 1], grades[j]
        return grades


students = [
    Student('Ива', 'a1', [3, 3, 4, 5, 4]),
    Student('Лина', 'a2', [5, 5, 4, 5, 3]),
    Student('Вера', 'a1', [4, 4, 3, 5, 4]),
    Student('Петя', 'a2', [3, 3, 3, 4, 3]),
    Student('Вова', 'b1', [3, 4, 3, 4, 5])
]
student = students[0]
students_sorted = student.my_sorted()

# students_sorted = sorted(students, key=lambda s: s.average_score())

for stud in students_sorted:
    print(f'{stud.fi}: {stud.average_score():.2f}')