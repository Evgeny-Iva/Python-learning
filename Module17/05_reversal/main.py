word = input('Введите строку: ')
x = word.index('h')
z = word.rindex('h')
print('Развёрнутая последовательность между первым и последним h:', word[z:x:-1])