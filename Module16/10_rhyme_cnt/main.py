def people_count(people):
    list_people = []
    for count in range(1, people + 1):
        list_people.append(count)
    return list_people

def people_deduction(list_people, people):
    for _ in range(people - 1):
        number = int(input('Какое число считать: '))
        if people - 1 < number:
            people_score = (number - 1) % people
        else:
            people_score = number
        people -= 1
        out = list_people[people_score]
        list_people.remove(out)
        print('Выбывает человек под номером', out)
    return list_people[0]

people = int(input('Ведите количество людей: '))
list_people = people_count(people)

print('Остался человек под номером', people_deduction(list_people, people))