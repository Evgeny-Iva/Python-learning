# TODO здесь писать код
def my_sorted(players):
    n = len(players)
    for i in range(n):
        for j in range(n - 1 - i):
            if players[j]['score'] < players[j + 1]['score']:
                players[j]['score'], players[j + 1]['score'] = players[j + 1]['score'], players[j]['score']
    return players


def new_dict(file_text):
    players = []
    for player in file_text.split('\n'):
        sub = player.split(' ')
        if int(sub[2]) >= 80:
            s = {'firstname': sub[0], 'name': sub[1], 'score': sub[2]}
            players.append(s)
    return players


def new_txt_file(players):
    f = open(r'second_tour.txt', 'w')
    f.write(f'{len(players)}\n')
    i = 1
    for player in players:
        s = f"{i}) {player['name'][0]}.{player['firstname']} {player['score']}\n"
        i += 1
        f.write(s)
        print(s)
    f.close()


with open(r'first_tour.txt', 'r') as f:
    file_text = f.read()

players = new_dict(file_text)
sorted_players = my_sorted(players)
new_txt_file(sorted_players)