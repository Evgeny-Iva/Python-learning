violator_songs = {
    'World in My Eyes': 4.86,
    'Sweetest Perfection': 4.43,
    'Personal Jesus': 4.56,
    'Halo': 4.9,
    'Waiting for the Night': 6.07,
    'Enjoy the Silence': 4.20,
    'Policy of Truth': 4.76,
    'Blue Dress': 4.29,
    'Clean': 5.83
}

# TODO здесь писать код
def song_selection(numbers_songs, violator_songs):
    songs_playlist = dict()
    song_time = 0
    count_replays = 0
    while count_replays != numbers_songs:
        count_replays += 1
        song_name = input('Введите название песни которую хотите добавить ')
        if song_name in violator_songs:
            songs_playlist[song_name] = violator_songs[song_name]
            song_time += violator_songs[song_name]
        else:
            print('Такая песня отсутствует!')
    return songs_playlist, song_time
    '''Функция получает количество песен и выводит название песен и длительность плейлиста'''


def name_duration(songs_playlist):
    for selected_song in songs_playlist:
        print('Название', selected_song, ' длительность', songs_playlist[selected_song])


numbers_songs = int(input('Введите количество песен '))
songs_playlist, song_time = song_selection(numbers_songs, violator_songs)
print('Список выбранных песен')
name_duration(songs_playlist)
print('Длительность выбранных песен', round(song_time, 2))