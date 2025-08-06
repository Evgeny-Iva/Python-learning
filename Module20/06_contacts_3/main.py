# TODO здесь писать код
contacts = {
    ('Иван', 'Иванов'): 8391,
    ('Мария', 'Петрова'): 1274,
    ('Алексей', 'Сидоров'): 5610,
    ('Ольга', 'Кузнецова'): 4823,
    ('Дмитрий', 'Смирнов'): 7592
}


def menu(contacts):
    new_contacts = {}
    flag = False
    while True:
        print('Введите номер действия:\n'
              '1 - Добавить контакт.\n'
              '2 - Найти контакт.\n'
              '3 - Выйти.')
        action = input()
        if action == '1':
            contacts, new_contacts, flag = add_contact(contacts, new_contacts)
        elif action == '2':
            quest_contact(contacts)
        elif action == '3':
            if flag == True:
                print('Список новых контактов.')
                for key, item in new_contacts.items():
                    print(key[0], key[1], item)
            break
        else:
            print('Ошибка')


def add_contact(contacts, new_contacts):
    add_name = input('Введите имя и фамилию нового контакта: ')
    add_number = int(input('Введите номер телефона: '))
    add_name = add_name.title()
    add_name = tuple(add_name.split())
    contacts[add_name] = add_number
    new_contacts[add_name] = add_number
    flag = True
    return contacts, new_contacts, flag


def quest_contact(contacts):
    name = input('Введите Фамилию или Имя для поиска: ')
    flag = True
    for key in contacts:
        if name.title() in key:
            flag = False
            print(key[0], key[1], contacts[key])
    if flag == True:
        print('Такого контакта нету.')


menu(contacts)