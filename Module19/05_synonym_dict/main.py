# TODO здесь писать код
def formation_synonyms(number_pair):
    nums_word = {1 : 'Первая', 2 : 'Вторя', 3 : 'Третья',
                 4 : 'Четвертая', 5 : 'Пятая',6 : 'Шестая',
                 7 : 'Седьмая', 8 : 'Восьмая', 9 : 'Девятая'}
    synonyms_pairs = dict()
    for replay in range(1, number_pair + 1):
        print(end='{} пара: '.format(nums_word[replay]))
        pairs_word = input()
        pairs_word = pairs_word.title()
        list_pairs_word = pairs_word.split()
        synonyms_pairs['{} пара'.format(nums_word[replay])]\
            = {list_pairs_word[0]: list_pairs_word[2]}
    return synonyms_pairs


def invocation_pairs(pairs_synonyms, word):
    found = False
    for key_pair in pairs_synonyms:
        for key, value in pairs_synonyms[key_pair].items():
            key, value = key.lower(), value.lower()
            if word == key:
                print('Синоним:', key)
                found = True
                break
            elif word == value:
                print('Синоним:', value)
                found = True
                break
        if found:
            break
    if not found:
        print('Такого слова в словаре нет.')


number_pair = int(input('Введите количество пар '))
pairs_synonyms = formation_synonyms(number_pair)
word = input('Введите слово: ').lower()
invocation_pairs(pairs_synonyms, word)
