# TODO здесь писать код
def menu():
    with open('message.txt', 'w', encoding='utf-8') as f:
        while True:
            print('1. Посмотреть текущий текст чата.\n'
            '2. Отправить сообщение.')
            choice = input()
            if choice == '1':
                reading()
            elif choice == '2':
                communication(f)
            else:
                print('Не верный ввод. Попробуй снова.')


def reading():
    try:
        with open('message.txt', 'r', encoding='utf-8') as f:
            for text in f:
                print(text, end='')
    except FileNotFoundError:
        print('Файл с сообщениями ещё не создан.')


def communication(f):
    name = input('Введите имя ')
    with open('message.txt', 'a', encoding='utf-8') as f:
        while True:
            message =input('Введите сообщение ')
            if message == 'Esc':
                break
            else:
                f.write(f'{name}: {message}\n')


menu()