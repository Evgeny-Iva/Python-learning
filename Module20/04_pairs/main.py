# TODO здесь писать код
your_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
new_list = [tuple(your_list[i:i+2]) for i in range(0, len(your_list), 2)]
print(new_list)
print(list(zip(your_list[::2], your_list[1::2])))