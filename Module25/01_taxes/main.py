# TODO здесь писать код
class Property:
    def __init__(self, worth):
        self.worth = worth


class Apartment(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 1000


class Car(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 200


class CountryHouse(Property):
    def __init__(self, worth):
        super().__init__(worth)

    def calculate_tax(self):
        return self.worth / 500

def interface():
    your_money = int(input('Сколько у вас денег?\n'))
    print('Какой объект считаем? \n1 - Квартиру \n2 - Машину \n3 - Загородный дом')
    my_object = input()

    if my_object == '1':
        worth = int(input('Введите стоимость: '))
        obj = Apartment(worth)
    elif my_object == '2':
        worth = int(input('Введите стоимость: '))
        obj = Car(worth)
    elif my_object == '3':
        worth = int(input('Введите стоимость: '))
        obj = CountryHouse(worth)
    else:
        print('Ошибка!')
        return

    tax = obj.calculate_tax()
    print(f'размер налога {tax:.2f}')

    if tax < your_money:
        your_money -= tax
        return your_money
    else:
        print('У вас недостаточно денег!')
        return your_money


money = interface()
print(f'У вас осталось {round(money, 2)} денег')