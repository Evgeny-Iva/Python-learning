def shifting(shift):
    n = [1, 2, 3, 4, 5]
    for nums_one in range(shift):
        x = n[4]
        n.remove(x)
        n.insert(0, x)
    return n


shift = int(input('Сдвиг: '))
print(shifting(shift))