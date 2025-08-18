# TODO здесь писать код
import random

class Unit:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.aa = 20

    def attack(self, other):
        other.hp -= self.aa
        print(f"Атакующий наносит {self.aa} урона. У противника осталось {other.hp} HP.")

unit_1 = Unit('1')
unit_2 = Unit('2')

x = random.randint(1, 2)
while unit_1.hp > 0 and unit_2.hp > 0:
    if x == 1:
        attacker = unit_1
        defender = unit_2
    else:
        attacker = unit_2
        defender = unit_1

    attacker.attack(defender)
    if defender.hp <= 0:
        print(f'{defender.name} пал в бою. Побеждает {attacker.name}!')
        break