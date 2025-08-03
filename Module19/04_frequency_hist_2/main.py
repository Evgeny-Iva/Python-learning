# TODO здесь писать код
def histogram(text):
    frequency = dict()
    for symbol in text:
        if symbol in frequency:
            frequency[symbol] += 1
        else:
            frequency[symbol] = 1
    return frequency


def common_histogram(frequency):
    sorted_frequency = dict()
    for symbol, value in frequency.items():
        if value not in sorted_frequency.keys():
            sorted_frequency[value] = [symbol]
        else:
            sorted_frequency[value].append(symbol)
    return sorted_frequency

text = input('Введите текст ')
dictionary_histogram = common_histogram(histogram(text))
for gram in dictionary_histogram:
    print(gram, ':',dictionary_histogram[gram])
