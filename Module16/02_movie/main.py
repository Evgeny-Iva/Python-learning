films = ['Крепкий орешек', 'Назад в будущее', 'Таксист',
         'Леон', 'Богемская рапсодия', 'Город грехов',
         'Мементо', 'Отступники', 'Деревня']

your_films = []
count_films = int(input('Сколько фильмов добавить: '))
for _ in range(count_films):
    my_films = input('Введите название фильма: ')

    if my_films in films:
        your_films.append(my_films)
    else:
        print('Ошибка: фильма', my_films, 'у нас нет :(')

print('Ваш список любимых фильмов:', your_films)