# TODO здесь писать код
import random

class People:
    def __init__(self, name, fullness=50, home=True):
        self.fullness =fullness
        self.name = name
        self.home = home

    def __str__(self):
        return (f'Человек {self.name}, сытость: {self.fullness},'
                f' дома: {self.home}')


class Home:
    def __init__(self, fridge=50, table=0):
        self.fridge = fridge
        self.table = table
        self.day = 0

    def __str__(self):
        return (f'Холодильник: {self.fridge},'
                f' Денег: {self.table}, День: {self.day}')


class Action:
    def __init__(self, person: People, home: Home):
        self.person = person
        self.home = home

    def eat(self):
        if self.home.fridge >= 10:
            self.person.fullness += 10
            self.home.fridge -= 10
            print(f'{self.person.name} поел и сытость теперь {self.person.fullness}')
        else:
            print('В холодильнике мало еды, нельзя поесть!')

    def work(self):
        self.person.fullness -= 10
        self.home.table += 10
        print(f'{self.person.name} поработал, сытость теперь'
              f' {self.person.fullness}, еда на столе {self.home.table}')

    def play(self):
        self.person.fullness -= 10
        print(f'{self.person.name} поиграл, сытость теперь {self.person.fullness}')

    def go_store(self):
        if self.home.table >= 10:
            self.home.table -= 10
            self.home.fridge += 10
            print(f'{self.person.name} сходил в магазин, еда в холодильнике теперь'
                  f' {self.home.fridge}, денег {self.home.table}')
        else:
            print('Недостаточно денег, чтобы сходить в магазин')

    def live_one_day(self):
        self.home.day += 1
        print(f'Прошел день: {self.home.day}')


def human_action(person: People, home: Home, action: Action):
    dice = random.randint(1, 6)
    print(f'Кубик: {dice}')

    if person.fullness < 20:
        action.eat()
    elif home.fridge < 10:
        action.go_store()
    elif home.table < 50:
        action.work()
    elif dice == 1:
        action.work()
    elif dice == 2:
        action.eat()
    else:
        action.play()

    action.live_one_day()


class House:
    def game(home: Home, person: People, actions: Action):
        while True:
            if person.fullness <= 0:
                print('Вы проиграли!')
                return
            elif home.day >= 365:
                print('Вы прошли игру!')
                return
            else:
                print()
                print(human)
                print(my_home)
                human_action(human, my_home, actions)


my_home = Home()
human = People('Андрей')
actions = Action(human, my_home)

House.game(my_home, human, actions)