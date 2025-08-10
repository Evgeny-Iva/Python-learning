import copy

site = {
    'html': {
        'head': {
            'title': 'Куплю/продам телефон недорого'
        },
        'body': {
            'h2': 'У нас самая низкая цена на iphone',
            'div': 'Купить',
            'p': 'продать'
        }
    }
}

# TODO здесь писать код
def key_search(site, search, name):
    result = None
    if search in site:
        site[search] = name
        result = site
        return result
    for key, values in site.items():
        if isinstance(values, dict):
            result = key_search(values, search, name)
            if result:
                return result
    return result


my_site = copy.deepcopy(site)
name = input('Введите название продукта для нового сайта: ')
my_name = 'Куплю/продам телефон недорого {}'.format(name)
my_name2 = 'У нас самая низкая цена на {}'.format(name)
search1, search2 = 'title', 'h2'
key_search(my_site, search1, my_name)
key_search(my_site, search2, my_name2)
print('Сайт для {}:'.format(name))
print(my_site)