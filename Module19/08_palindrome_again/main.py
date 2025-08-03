# TODO здесь писать код
def histogram(text):
    frequency = dict()
    for symbol in text:
        if symbol in frequency:
            frequency[symbol] += 1
        else:
            frequency[symbol] = 1
    return frequency


def sum_num(char_counts):
    odd_count = 0
    for count in char_counts.values():
        if count % 2 != 0:
            odd_count += 1
    return odd_count


def palidrom(word, odd_count):
    if len(word) % 2 == 0:
        if odd_count == 0:
            print('Можно сделать палиндромом.')
        else:
            print('Нельзя сделать палиндромом.')
    else:
        if odd_count == 1:
            print('Можно сделать палиндромом.')
        else:
            print('Нельзя сделать палиндромом.')


word = input('Введите строку: ').lower()
char_counts = histogram(word)
odd_count = sum_num(char_counts)
palidrom(word, odd_count)