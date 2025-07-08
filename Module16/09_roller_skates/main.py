def my_size_skates(people):
    pair_size = []
    for pair in range(skates_count):
        print('Размер', pair + 1,'-й пары:', end=' ')
        size_skates = int(input(''))
        pair_size.append(size_skates)
    return pair_size

def my_size_leg(skates_count):
    leg_size = []
    for people_leg in range(people):
        print('Размер ноги', people_leg + 1,'-го человека:', end=' ')
        leg = int(input(''))
        leg_size.append(leg)
    return leg_size

def count_people(people, skates_count):
    count_people = 0
    pair_size = my_size_skates(people)
    leg_size = my_size_leg(skates_count)
    for skate in pair_size:
        for _ in leg_size:
            if skate == _:
                count_people += 1
    return count_people

people = int(input('Кол-во людей: '))
skates_count = int(input('Кол-во коньков: '))
print('Наибольшее кол-во людей, которые могут взять ролики:', count_people(people, skates_count))