def duplicate_delete(set_video_card):
    for video in set_video_card:
        x = 0
        for video_2 in set_video_card:
            if video == video_2:
                x += 1
        if x >= 2:
            for _ in range(x):
                set_video_card.remove(video)
    return set_video_card

count = int(input('Количество видеокарт: '))
set_video_card = []
for replay in range(count):
    print('Видеокарта', replay + 1, ':',end=' ')
    video_card = input()
    set_video_card.append(video_card)
print('Старый список видеокарт:',set_video_card)
print('Новый список видеокарт:',duplicate_delete(set_video_card))