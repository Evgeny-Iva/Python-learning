def caesar_cipher(word, shift):
    letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    my_list = [(letters[(letters.index(sym) + shift) % 33]
                if sym != ' ' else ' ') for sym in word]
    new_text = ''
    for sym_word in my_list:
        new_text += sym_word
    return  new_text


word = input('Введите сообщение: ')
shift = int(input('Введите сдвиг: '))

print(caesar_cipher(word, shift))