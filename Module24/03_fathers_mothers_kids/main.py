# TODO здесь писать код
import random

class Dad:
    def __init__(self, name, age, list_baby):
        self.name = name
        self.age = age
        self.list_baby = list_baby

    def info(self):
        print(f'Имя {self.name}\nВозраст {self.age}'
              f'\nсписок детей: {self.list_baby}')



class Baby:
    def __init__(self, name, age, state_calm=True, state_hunger=False):
        self.name = name
        self.age = age
        self.state_calm = state_calm
        self.state_hunger = state_hunger

    def info(self):
        print(f'Имя {self.name}\nВозраст {self.age} \nСостояние покоя {self.state_calm}'
                     f' \nСостояние голода {self.state_hunger}')

    def __str__(self):
        print(f'Имя {self.name}'
                f'\nСостояние покоя: {self.state_calm}'
                f'\nСостояние голода: {self.state_hunger}')


def action(baby: Baby, dad: Dad):
    while True:
        print('Ваши действия: \nСообщить информацию о себе 1. \nУспокоить ребёнка 2.'
              ' \nПокормить ребенка 3. \nСтатус ребёнка 4.')
        act = input('Выберите действие: ')
        if act == '1':
            dad.info()
        elif act == '2':
            baby.state_calm = True
            return
        elif act == '3':
            baby.state_hunger = False
            return
        elif act == '4':
            baby.info()
        else:
            print('Ошибка')


def game(baby: Baby, dad: Dad):
    while True:
        status = random.randint(1, 2)
        if status == 1:
            baby.state_calm = False
            print('Ребенок не спокоен!')
        else:
            baby.state_hunger = True
            print('Ребенок проголодался!')

        action(baby, dad)


baby = Baby('Tana', '3 года')
dad = Dad('Ivan', '25 лет', {'Tana':'3 года'})

game(baby, dad)