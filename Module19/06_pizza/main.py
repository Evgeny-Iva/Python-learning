# TODO здесь писать код
def list_orders_pizza(number_orders):
    list_orders = dict()
    num_dict = {
        1: 'Первый', 2: 'Второй', 3: 'Третий',
        4: 'Четвертый', 5: 'Пятый', 6: 'Шестой',
        7: 'Седьмой', 8: 'Восьмой', 9: 'Девятый'
    }
    for orders in range(1, number_orders + 1):
        print(end='{} заказ: '.format(num_dict[orders]))
        orders_pizza = input()
        orders_pizza = orders_pizza.title()
        words = orders_pizza.split()
        quantity = int(words[2])
        if words[0] not in list_orders:
            list_orders[words[0]] = {words[1]: quantity}
        else:
            if words[1] not in list_orders[words[0]]:
                list_orders[words[0]][words[1]] = quantity
            else:
                list_orders[words[0]][words[1]] += quantity
    return list_orders


def print_orders(list_name_orders):
    for name_orders_pizza in list_name_orders:
        print('{}:'.format(name_orders_pizza))
        for orders_pizza in list_name_orders[name_orders_pizza]:
            print('\t{}: {}'.format(orders_pizza, \
                                    list_name_orders[name_orders_pizza][orders_pizza]))


number_orders = int(input('Введите количество заказов '))
list_name_orders = list_orders_pizza(number_orders)
print_orders(list_name_orders)
