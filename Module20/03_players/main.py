players = {
    ("Ivan", "Volkin"): (10, 5, 13),
    ("Bob", "Robbin"): (7, 5, 14),
    ("Rob", "Bobbin"): (12, 8, 2)
}
def tuple_players(players):
    list_players = []
    for key, item in players.items():
        list_players.append(key + item)
    return list_players


print(tuple_players(players))
