# TODO здесь писать код
def is_prime(text):
    text_split = dict()
    text_resul = []
    for key, sim in enumerate(text):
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


text = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(is_prime(text))