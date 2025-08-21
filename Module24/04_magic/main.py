# TODO здесь писать код
class Water:
    name = 'Вода'

    def __str__(self):
        return self.name

    def __add__(self, other):
        if isinstance(other, Air):
            return Storm()
        elif isinstance(other, Fire):
            return Steam()
        elif isinstance(other, Earth):
            return Mud()
        elif isinstance(other, Energy):
            return LifeForce()
        return None


class Air:
    name = 'Воздух'

    def __str__(self):
        return self.name

    def __add__(self, other):
        if isinstance(other, Water):
            return Storm()
        elif isinstance(other, Fire):
            return Lightning()
        elif isinstance(other, Earth):
            return Dust()
        elif isinstance(other, Energy):
            return WindPower()
        return None


class Fire:
    name = 'Огонь'

    def __str__(self):
        return self.name

    def __add__(self, other):
        if isinstance(other, Water):
            return Steam()
        elif isinstance(other, Air):
            return Lightning()
        elif isinstance(other, Earth):
            return Lava()
        elif isinstance(other, Energy):
            return FlameEnergy()
        return None


class Earth:
    name = 'Земля'

    def __str__(self):
        return self.name

    def __add__(self, other):
        if isinstance(other, Water):
            return Mud()
        elif isinstance(other, Air):
            return Dust()
        elif isinstance(other, Fire):
            return Lava()
        elif isinstance(other, Energy):
            return Crystal()
        return None


class Energy:
    name = 'Энергия'

    def __str__(self):
        return self.name

    def __add__(self, other):
        if isinstance(other, Water):
            return LifeForce()
        elif isinstance(other, Air):
            return WindPower()
        elif isinstance(other, Earth):
            return Crystal()
        elif isinstance(other, Fire):
            return FlameEnergy()
        return None


class Storm:
    name = 'Шторм'
    def __str__(self):
        return self.name


class Steam:
    name = 'Пар'
    def __str__(self):
        return self.name


class Mud:
    name = 'Грязь'
    def __str__(self):
        return self.name


class LifeForce:
    name = 'Жизненная сила'
    def __str__(self):
        return self.name


class Lightning:
    name = 'Молния'
    def __str__(self):
        return self.name


class Dust:
    name = 'Пыль'
    def __str__(self):
        return self.name


class WindPower:
    name = 'Сила ветра'
    def __str__(self):
        return self.name


class Lava:
    name = 'Лава'
    def __str__(self):
        return self.name


class Crystal:
    name = 'Кристалл'
    def __str__(self):
        return self.name


class FlameEnergy:
    name = 'Энергия пламени'
    def __str__(self):
        return self.name


def magic(name):
    if name == 'Вода':
        return Water()
    elif name == 'Воздух':
        return Air()
    elif name == 'Огонь':
        return Fire()
    elif name == 'Земля':
        return Earth()
    elif name == 'Энергия':
        return Energy()


def spell_list(elements):
    for e1, e2 in elements:
        result = e1 + e2
        if result:
            print(f'{e1} + {e2} = {result}')
        else:
            print(f'{e1} + {e2} = None')


def spell_cast(elements):
    name1 = input('Введите элемент ')
    name2 = input('Введите элемент ')
    e1 = magic(name1)
    e2 = magic(name2)
    result = e1 + e2
    if result:
        print(f'{e1} + {e2} = {result}')
    else:
        print(f'{e1} + {e2} = None')


elements = [
    (Water(), Air()),
    (Water(), Fire()),
    (Water(), Earth()),
    (Air(), Fire()),
    (Air(), Earth()),
    (Fire(), Earth()),
    (Water(), Energy()),
    (Energy(), Fire()),
    (Energy(), Earth()),
]

spell_list(elements)
spell_cast(elements)

