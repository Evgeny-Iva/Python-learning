def word_reverse(word_letter):
    for letter_one in range(len(word_letter)):
        for letter_two in range(letter_one, len(word_letter)):
            word_letter[letter_two], word_letter[letter_one] =\
                word_letter[letter_one], word_letter[letter_two]
    return word_letter

word = input('Введите слово: ')
word_letter = []
list_latter = []
list_latter.extend(word)
word_letter.extend(word)

if word_reverse(word_letter) == list_latter:
    print('Слово является палиндромом')
else:
    print('Слово не является палиндромом')
