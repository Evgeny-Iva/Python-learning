students = {
    1: {
        'name': 'Bob',
        'surname': 'Vazovski',
        'age': 23,
        'interests': ['biology, swimming']
    },
    2: {
        'name': 'Rob',
        'surname': 'Stepanov',
        'age': 24,
        'interests': ['math', 'computer games', 'running']
    },
    3: {
        'name': 'Alexander',
        'surname': 'Krug',
        'age': 22,
        'interests': ['languages', 'health food']
    }
}


def f(students):
    lst = []
    id_age = []
    string = ''
    for id, info in students.items():
        my_tuple = id, info['age']
        id_age.append(tuple(my_tuple))
        lst += (info['interests'])
        string += info['surname']
    cnt = len(string)
    lst = set(lst)
    return lst, cnt, id_age


my_lst, l, id_age = f(students)
print(' Список пар «ID студента — возраст»:', id_age, '\n',
      'Полный список интересов всех студентов:', my_lst, '\n',
      'Общая длина всех фамилий студентов:', l)

# TODO исправить код
