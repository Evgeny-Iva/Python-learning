import random
from pprint import pformat


class Hero:
    # Базовый класс, который не подлежит изменению
    # У каждого наследника будут атрибуты:
    # - Имя
    # - Здоровье
    # - Сила
    # - Жив ли объект
    # Каждый наследник будет уметь:
    # - Атаковать
    # - Получать урон
    # - Выбирать действие для выполнения
    # - Описывать своё состояние

    max_hp = 150
    start_power = 10

    def __init__(self, name):
        self.name = name
        self.__hp = self.max_hp
        self.__power = self.start_power
        self.__is_alive = True

    def get_hp(self):
        return self.__hp

    def set_hp(self, new_value):
        self.__hp = max(new_value, 0)

    def get_power(self):
        return self.__power

    def set_power(self, new_power):
        self.__power = new_power

    def is_alive(self):
        return self.__is_alive

    # Все наследники должны будут переопределять каждый метод базового класса (кроме геттеров/сеттеров)
    # Переопределенные методы должны вызывать методы базового класса (при помощи super).
    # Методы attack и __str__ базового класса можно не вызывать (т.к. в них нету кода).
    # Они нужны исключительно для наглядности.
    # Метод make_a_move базового класса могут вызывать только герои, не монстры.
    def attack(self, target):
        # Каждый наследник будет наносить урон согласно правилам своего класса
        raise NotImplementedError("Вы забыли переопределить метод Attack!")

    def take_damage(self, damage):
        # Каждый наследник будет получать урон согласно правилам своего класса
        # При этом у всех наследников есть общая логика, которая определяет жив ли объект.
        print("\t", self.name, "Получил удар с силой равной = ", round(damage), ". Осталось здоровья - ", round(self.get_hp()))
        # Дополнительные принты помогут вам внимательнее следить за боем и изменять стратегию, чтобы улучшить выживаемость героев
        if self.get_hp() <= 0:
            self.__is_alive = False

    def make_a_move(self, friends, enemies):
        # С каждым днём герои становятся всё сильнее.
        self.set_power(self.get_power() + 0.1)

    def __str__(self):
        # Каждый наследник должен выводить информацию о своём состоянии, чтобы вы могли отслеживать ход сражения
        raise NotImplementedError("Вы забыли переопределить метод __str__!")


class Healer(Hero):
    # Целитель:
    # Атрибуты:
    def __init__(self, name):
        super().__init__(name)
        self.magic_power = self.start_power * 3
    # - магическая сила - равна значению НАЧАЛЬНОГО показателя силы умноженному на 3 (self.__power * 3)

    def __str__(self):
        return f'Healer {self.name}: HP={round(self.get_hp(),1)}'

    # Методы:
    def attack(self, target):
        damage = self.get_power() / 2
        target.take_damage(damage)
    # - атака - может атаковать врага, но атакует только в половину силы self.__power

    def take_damage(self, damage):
        increased_damage = damage * 1.2
        super().take_damage(increased_damage)
    # - получение урона - т.к. защита целителя слаба - он получает на 20% больше урона (1.2 * damage)

    def heal(self, target):
        target.set_hp(target.get_hp() + self.magic_power)
    # - исцеление - увеличивает здоровье цели на величину равную своей магической силе

    def make_a_move(self, friends, enemies):
        super().make_a_move(friends, enemies)
        ally_to_heal = None
        threshold = self.max_hp * 0.5
        for ally in friends:
            if ally.is_alive() and ally.get_hp() < threshold:
                ally_to_heal = ally
                break
        if ally_to_heal:
            self.heal(ally_to_heal)
        else:
            for enemy in enemies:
                if enemy.is_alive():
                    self.attack(enemy)
                    break
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # исцеление) на выбранную им цель


class Tank(Hero):
    # Танк:
    # Атрибуты:
    def __init__(self, name):
        super().__init__(name)
        self.defense = 1
        self.shield_raised = False
    # - показатель защиты - изначально равен 1, может увеличиваться и уменьшаться
    # - поднят ли щит - танк может поднимать щит, этот атрибут должен показывать поднят ли щит в данный момент

    def __str__(self):
        return f'Tank {self.name}: HP={round(self.get_hp(),1)}'

    # Методы:
    def attack(self, target):
        damage = self.get_power() / 2
        target.take_damage(damage)
    # - атака - атакует, но т.к. доспехи очень тяжелые - наносит половину урона (self.__power)

    def take_damage(self, damage):
        increased_damage = damage / self.defense
        super().take_damage(increased_damage)
    # - получение урона - весь входящий урон делится на показатель защиты (damage/self.defense) и только потом отнимается от здоровья

    def shield_up(self):
        if self.shield_raised:
            print('Щит поднят')
        else:
            self.shield_raised = True
            self.defense *= 2
    # - поднять щит - если щит не поднят - поднимает щит. Это увеличивает показатель брони в 2 раза, но уменьшает показатель силы в 2 раза.

    def shield_down(self):
        if self.shield_raised:
            self.shield_raised = False
            self.defense /= 2
        print('Щит опущен')
    # - опустить щит - если щит поднят - опускает щит. Это уменьшает показатель брони в 2 раза, но увеличивает показатель силы в 2 раза.

    def make_a_move(self, friends, enemies):
        if not self.shield_raised:
            self.shield_up()
        elif enemies:
            self.attack(enemies[0])
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # поднять щит/опустить щит) на выбранную им цель


class Attacker(Hero):
    # Убийца:
    def __init__(self, name):
        super().__init__(name)
        self.damage_coefficient = 1
    # Атрибуты:
    # - коэффициент усиления урона (входящего и исходящего)

    def __str__(self):
        return f'Attacker {self.name}: HP={round(self.get_hp(),1)}'

    # Методы:
    def attack(self, target):
        damage = self.get_power() * self.damage_coefficient
        target.take_damage(damage)
    # - атака - наносит урон равный показателю силы (self.__power) умноженному на коэффициент усиления урона (self.power_multiply)
    # после нанесения урона - вызывается метод ослабления power_down.

    def take_damage(self, damage):
        increased_damage = damage * self.damage_coefficient
        super().take_damage(increased_damage)
    # - получение урона - получает урон равный входящему урона умноженному на половину коэффициента усиления урона - damage * (
    # self.power_multiply / 2)

    def power_up(self):
        if self.damage_coefficient:
            print('Урон увеличен')
        else:
            self.damage_coefficient = 2
    # - усиление (power_up) - увеличивает коэффициента усиления урона в 2 раза

    def power_down(self):
        if self.damage_coefficient:
            self.damage_coefficient = 1
        print('Урон уменьшен')
    # - ослабление (power_down) - уменьшает коэффициента усиления урона в 2 раза

    def  make_a_move(self, friends, enemies):
        if self.damage_coefficient < 2:
            self.power_up()
        else:
            if enemies:
                self.attack(enemies[0])
            else:
                print("Нет врагов для атаки")
    # - выбор действия - получает на вход всех союзников и всех врагов и на основе своей стратегии выполняет ОДНО из действий (атака,
    # усиление, ослабление) на выбранную им цель