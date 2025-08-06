# TODO здесь писать код
def my_sort(tpl):
    for num in tpl:
        if num == float:
            tpl = sorted(list(tpl))
            return tuple(tpl)
        else:
            return tpl



tpl = (6, 3, -1, 8, 4, 10, -5.1)
print(my_sort(tpl))