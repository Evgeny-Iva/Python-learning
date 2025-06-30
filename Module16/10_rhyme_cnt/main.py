people = int(input('Ведите количество людей: '))
list_people = []
for count in range(1, people + 1):
    list_people.append(count)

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

print('Остался человек под номером', list_people)