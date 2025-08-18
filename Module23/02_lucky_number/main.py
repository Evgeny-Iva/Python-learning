# TODO здесь писать код
import random

def lucky():
    num_sum = 0
    try:
        with open('out_file.txt', 'w') as file:
            while num_sum <= 777:
                num = int(input('Введите число '))
                file.write(str(num) + '\n')
                r = random.randint(0, 13)
                if r == 13:
                    raise ValueError
                num_sum += num

    except ValueError:
        print('Вас постигла неудача!')
    print(num_sum)

lucky()