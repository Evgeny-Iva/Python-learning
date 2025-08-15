# TODO здесь писать код
def check():
    with open('registrations_good.log', 'w', encoding='utf-8') as good, \
        open(r'registrations_bad.log', 'w', encoding='utf-8') as bad:

        with open('registrations.txt', encoding='utf-8') as file:
            text = file.read()

        for line in text.split('\n'):
            try:
                parts = line.split()
                if len(parts) == 3:
                    x = {'name': parts[0], 'mail': parts[1], 'age': parts[2]}
                else:
                    raise IndexError('НЕ присутствуют все три поля')

                if any(char.isdigit() for char in x['name']):
                    raise NameError('Имя содержит цифры')

                if '@' not in x['mail'] and '.' not in x['mail']:
                    raise SyntaxError('Почта не содержит @ или .')

                if x['age'].isdigit():
                    age_num = int(x['age'])
                    if not (10 <= age_num and 99 >= age_num):
                        raise ValueError('Не подходящий возраст')
                else:
                    raise ValueError('Не является цифрой')

                good.write(line + '\n')

            except Exception as e:
                bad.write(f'Ошибка в записи: {line}\nПричина: {str(e)}\n\n')

check()