# TODO здесь писать код
def recursion(num):
    if num == 0:
        return 1
    else:
        recursion(num - 1)
        return print(num)


num = recursion(10)
