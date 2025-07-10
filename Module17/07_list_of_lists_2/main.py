def opening(nice_list):
    new_list = []
    for nice in nice_list:
        for nice_2 in nice:
            new_list.extend(nice_2)
    return new_list


nice_list = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[10, 11, 12], [13, 14, 15], [16, 17, 18]]]
print('Ответ:', opening(nice_list))