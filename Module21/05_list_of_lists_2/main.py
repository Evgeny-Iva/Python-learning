nice_list = [1, 2, [3, 4], [[5, 6, 7], [8, 9, 10]],
             [[11, 12, 13], [14, 15], [16, 17, 18]]]

# TODO здесь писать код
def my_sum(my_list, num_sum):
    if isinstance(my_list, list or set or tuple):
        for num in my_list:
            if isinstance(num, int):
                num_sum.append(num)
            else:
                my_sum(num, num_sum)
        return num_sum
    return num_sum


my_list = []
print(my_sum(nice_list, my_list))