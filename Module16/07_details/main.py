def search_details(detail, shop):
    count_detail = 0
    price = 0
    for nums in range(len(shop)):
        if shop[nums][0] == detail:
            count_detail += 1
            price += shop[nums][1]
    return count_detail, price

shop = [['каретка', 1200],
        ['шатун', 1000],
        ['седло', 300],
        ['педаль', 100],
        ['седло', 1500],
        ['рама', 12000],
        ['обод', 2000],
        ['шатун', 200],
        ['седло', 2700]]
detail = input('Название детали: ')
count_detail, price = search_details(detail, shop)
print('Кол-во деталей -', count_detail)
print('Общая стоимость —', price)