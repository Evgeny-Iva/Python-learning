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

class Group:
    def __init__(self, students):
        self.students = students

    def distribution(self):
        groups = {}
        for stud in self.students:
            group_name = stud.group
            if group_name not in groups:
                groups[group_name] = []
            groups[group_name].append(stud)
        return groups

def my_print(students_sorted, result):
    for stud in students_sorted:
        print(f'{stud.fi}: {stud.average_score():.2f}')

    for group_name, members in result.items():
        print(f"Группа {group_name}: {[student.fi for student in members]}")

students = [
    Student('Ива', 'a1', [3, 3, 4, 5, 4]),
    Student('Лина', 'a2', [5, 5, 4, 5, 3]),
    Student('Вера', 'a1', [4, 4, 3, 5, 4]),
    Student('Петя', 'a2', [3, 3, 3, 4, 3]),
    Student('Вова', 'b1', [3, 4, 3, 4, 5])
]

students_sorted = sorted(students, key=lambda s: s.average_score())

group = Group(students)
result = group.distribution()

my_print(students_sorted, result)
