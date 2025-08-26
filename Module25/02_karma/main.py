# TODO здесь писать код
import random

class KillError(Exception):
    pass

class DrunkError(Exception):
    pass

class CarCrashError(Exception):
    pass

class GluttonyError(Exception):
    pass

class DepressionError(Exception):
    pass


class Carma:
    def __init__(self, my_carma):
        self.my_carma = my_carma

    def one_day(self):
        series = 0
        while self.my_carma <= 500:
            series += 1
            try:
                maybe_raise_error()
                self.my_carma += random.randint(1, 7)
            except (KillError, DrunkError, CarCrashError,
                    GluttonyError, DepressionError) as e:
                with open('karma.log', 'a', encoding='utf-8') as f:
                    f.write(f"Произошла ошибка на цикле {series}: {e}\n")
        print('Монах достиг просветления')


def maybe_raise_error():
    if random.randint(1, 10) == 1:
        error = random.choice([KillError, DrunkError, CarCrashError
                                  , GluttonyError, DepressionError])
        raise error(f"Возникла ошибка: {error.__name__}")


carma = Carma(0)
carma.one_day()
