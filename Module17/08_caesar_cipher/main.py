def counting(word, shift):
    letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    word.replace(' ', '')
    count = 0
    l_new = []
    count_space = []
    for letter_word in word:
        count += 1
        if letter_word != ' ':
            letter_index = letters.index(letter_word)
            l_new.append(letter_index)
        else:
            count_space.append(count)
    return l_new, count_space


def shifting_text(word, shift):
    l_new, count_space = counting(word, shift)
    letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    compile_space = 0
    count_letters = 0
    new_word = ''
    for l_index in l_new:
        l_index += shift
        count_letters += 1
        if l_index >= 33:
            l_index = abs(33 - l_index)
        if count_space != []:
            if count_letters == count_space[compile_space]:
                new_word += ' '
                compile_space += 1
        if compile_space == len(count_space):
            compile_space = 0
        new_word += (letters[l_index])
    return new_word


word = input('Введите сообщение: ')
shift = int(input('Введите сдвиг: '))
print(shifting_text(word, shift))