# TODO здесь писать код
array_1 = [1, 5, 10, 20, 40, 80, 100]
array_2 = [6, 7, 20, 80, 100]
array_3 = [3, 4, 15, 20, 30, 70, 80, 120]


set(array_1) & set(array_2) & set(array_3)
list(set(array_1) & set(array_2) & set(array_3))
result = [x for x in array_1 if x not in array_2 and x not in array_3]
result2 = set(array_1) - set(array_2) - set(array_3)
