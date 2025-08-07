# TODO здесь писать код
def pairs(my_str, my_tuple):
    my_pairs = []
    if len(my_str) == len(my_tuple):
        for num in range(len(my_str)):
            new_pairs = (my_str[num], my_tuple[num])
            my_pairs.append(new_pairs)
    print(zip(my_pairs))
    for x in my_pairs:
        print(x)


my_str = 'abcd'
my_tuple = (10, 20, 30, 40)
pairs(my_str, my_tuple)