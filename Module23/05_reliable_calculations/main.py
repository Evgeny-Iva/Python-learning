# TODO здесь писать код
import math

def get_sage_sqrt(number):
    return math.sqrt(number)


def check(numbers):
    for number in numbers:
        try:
            number = float(number)
            if int(number) > 0:
                result = get_sage_sqrt(number)
                print(f"Квадратный корень numbers {number}: {result}")
            else:
                raise ValueError('Значение меньше нуля или не является числом')
        except ValueError:
            continue

numbers = [16, 25, -9, 0, 4.5, "abc", 5]
check(numbers)