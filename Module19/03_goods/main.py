goods = {
    'Лампа': '12345',
    'Стол': '23456',
    'Диван': '34567',
    'Стул': '45678',
}

store = {
    '12345': [
        {'quantity': 27, 'price': 42},
    ],
    '23456': [
        {'quantity': 22, 'price': 510},
        {'quantity': 32, 'price': 520},
    ],
    '34567': [
        {'quantity': 2, 'price': 1200},
        {'quantity': 1, 'price': 1150},
    ],
    '45678': [
        {'quantity': 50, 'price': 100},
        {'quantity': 12, 'price': 95},
        {'quantity': 43, 'price': 97},
    ],
}

# TODO здесь писать код
def sorted_store(list_product, goods, store):
    for product in goods:
        id_product = goods[product]

        all_quantity = 0
        all_price = 0
        for item in store[id_product]:
            item['price'] = item['price'] * item['quantity']
            all_quantity += item['quantity']
            all_price += item['price']
        list_product[product] = {'quantity': all_quantity, 'price': all_price}


def print_store(my_store):
    for my_list in list_product:
        print(my_list, '-', list_product[my_list]['quantity'],
              'штук, стоимость', list_product[my_list]['price'], 'рублей')


list_product = dict()
my_store = sorted_store(list_product, goods, store)
print_store(my_store)
