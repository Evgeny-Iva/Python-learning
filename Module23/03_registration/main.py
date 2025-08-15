# TODO здесь писать код
with open(r'registrations_bad.log', 'w', encoding='utf-8') as bad:
    with open('registrations.txt', encoding='utf-8') as file:
        text = file.read()

    for line in text.split('\n'):
        try:
            line = line.split()
            if len(line) == 3:
                x = {'name': line[0], 'mail': line[1], 'age': line[2]}
            else:
                raise IndexError('НЕ присутствуют все три поля')

            if any(char.isdigit() for char in x['name']):
                raise NameError('Имя содержит цифры')
            else:
                print('Все верно')

            if '@' in x['mail'] and '.' in x['mail']:
                print('Все верно')
            else:
                raise SyntaxError('Почта не содержит @ или .')

            if x['age'].isdigit():
                age_num = int(x['age'])
                if 10 <= age_num and 99 >= age_num:
                    print('Все верно')
                else:
                    raise ValueError('Не подходяший возраст')
            else:
                raise ValueError('Не является цифрой')

        except Exception as e:
            bad.write(f'Ошибка в записи: {line}\nПричина: {str(e)}\n\n')