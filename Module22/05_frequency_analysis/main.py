# TODO здесь писать код
def histogram(text):
    frequency = dict()
    count = 0
    for symbol in text:
        if symbol not in  ',.!?:; ':
            count += 1
            if symbol in frequency :
                frequency[symbol] += 1
            else:
                frequency[symbol] = 1
    return frequency, count


def percent_letters(frequency, count):
    for key, item in frequency.items():
        num = item / count
        frequency[key] = num
    return frequency



def my_print(frequency):
    for key, item in frequency.items():
        print(key, item)


with open('text.txt', encoding='utf-8') as file:
    text = file.read()
text = text.lower()
frequency, count = histogram(text)
percent_letters(frequency, count)
my_print(frequency)