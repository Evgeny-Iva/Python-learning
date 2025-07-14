nice_list = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[10, 11, 12], [13, 14, 15], [16, 17, 18]]]
new_list = [opening for list_2 in nice_list for list_3 in list_2 for opening in list_3]
print('Ответ:', new_list)