# TODO здесь писать код
from zipfile import ZipFile

def histogram(text):
    frequency = dict()
    count = 0
    for symbol in text:
        if symbol not in  ',.!?:;°=/№—&“„…–»«*" `0123456789][)(-\'   ':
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
        print(key, f"{item:.5f}")



with ZipFile('voina-i-mir.zip', 'r') as zip_ref:
    zip_ref.extractall()
with open('voyna-i-mir.txt', encoding='utf-8') as file:
    text = file.read()
text = text.lower()
frequency, count = histogram(text)
percent_letters(frequency, count)
my_print(frequency)





