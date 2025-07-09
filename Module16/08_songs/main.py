def music_list(music_count):
    my_time_songs = 0
    for replay in range(music_count):
        print('Название', replay + 1,'-й песни:', end=' ')
        music = input()
        for songs_list in violator_songs:
            if music == songs_list[0]:
                my_time_songs += songs_list[1]
    return my_time_songs

violator_songs = [
    ['World in My Eyes', 4.86],
    ['Sweetest Perfection', 4.43],
    ['Personal Jesus', 4.56],
    ['Halo', 4.9],
    ['Waiting for the Night', 6.07],
    ['Enjoy the Silence', 4.20],
    ['Policy of Truth', 4.76],
    ['Blue Dress', 4.29],
    ['Clean', 5.83]]

music_count = int(input('Сколько песен выбрать? '))
print('Общее время звучания песен:', music_list(music_count), 'минуты')