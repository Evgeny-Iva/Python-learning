import random
def generation(n):
    nums = [random.randint(0, n) for _ in range(n)]
    number = [(1 if x % 2 == 0 else x % 5) for x in nums]
    return number


n = int(input('Введите длину списка: '))
print(generation(n))