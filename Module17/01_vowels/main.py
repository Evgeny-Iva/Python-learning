def vowels(text):
    letters = 'аоуэиыеёюя'
    lis = [c for c in text if c in letters]
    return lis

text = input("Введите текст: ")
lis = vowels(text)
print('Список гласных букв:',lis)
print('Длина списка:', len(lis))