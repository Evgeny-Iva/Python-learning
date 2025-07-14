import random
def win_teem(teem_1, teem_2):
    win_teem = []
    for count in range(len(teem_1)):
        if teem_1[count] > teem_2[count]:
            win_teem.insert(count, teem_1[count])
        else:
            win_teem.insert(count, teem_2[count])
    return win_teem


teem_1 = [round(random.uniform(5, 10), 2) for _ in range(20)]
teem_2 = [round(random.uniform(5, 10), 2) for _ in range(20)]
print('Первая команда:', teem_1)
print('Вторая команда:', teem_2)
print('Победители тура:', win_teem(teem_1, teem_2))