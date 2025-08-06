# TODO здесь писать код
def is_prime(text):
    text_split = dict()
    text_resul = []
    text = text.replace(' ', '')
    for key, sim in enumerate(text):
        key += 1
        text_split[key] = sim
        flag = True
        if key > 1:
            for num in range(2, key):
                if key % num == 0:
                    flag = False
        else:
            flag = False

        if flag == True:
            text_resul.append(sim)
    return text_resul


text = 'О Дивный Новый мир!'
print(is_prime(text))