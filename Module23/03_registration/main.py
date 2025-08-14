# TODO здесь писать код
a = []
with open('registrations.txt', encoding='utf-8') as file:
    text = file.read()
    for line in text.split():
        s = {'name': line[0], 'mail': line[1], 'ang': line[2]}
        a.append(s)

for people in a:
    name = name
    if any(char.isdigit() for char in name):
        print('Имя содержит цифры')
    else:
        print('Все верно')

    if '@' in name and '.' in name:
        print('Все верно')
    else:
        print('Почта не содержит @ или .')

    if age.isdigit():
        age_num = int(age)
        if 10 <= age_num and 99 >= age_num:
            print('Все верно')
        else:
            print('Не подходяший возраст')
    else:
        print('Не является цифрой')