def shift_fun(n, shift):
    for nums_one in range(shift):
        x = n[4]
        n.remove(x)
        n.insert(0, x)
    return n


shift = int(input('Сдвиг: '))
n = [1, 2, 3, 4, 5]
print(shift_fun(n, shift))