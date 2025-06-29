pair_size = []
skates_count = int(input('Кол-во коньков: '))
for pair in range(skates_count):
    print('Размер', pair + 1,'-й пары:', end=' ')
    size_skates = int(input(''))
    pair_size.append(size_skates)

leg_size = []
people = int(input('Кол-во людей: '))
for people_leg in range(people):
    print('Размер ноги', people_leg + 1,'-го человека:', end=' ')
    leg = int(input(''))
    leg_size.append(leg)

count_people = 0
for skate in pair_size:
    for _ in leg_size:
        if skate == _:
            count_people += 1

print('Наибольшее кол-во людей, которые могут взять ролики:', count_people)