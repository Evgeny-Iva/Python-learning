# TODO здесь писать код
def my_sum(my_list, num_sum):
    for num in my_list:
        if isinstance(num, int):
            num_sum.append(num)
        else:
            my_sum(num, num_sum)
    return num_sum



my_list = [[1, 2, [3]], [1], 3]
num_sum = []
print(sum(my_sum(my_list, num_sum)))
