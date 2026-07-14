# Write a function shuffle_for_flash_game that takes num_of_player as input and return shuffled cards in form [{"p1": [c_1, c_2, c_3]}, …. {"pn": [c4, c5, c6]}]

import random

def shuffle_for_flash_game(num_of_player):
    cards = list(range(1, 53))  
    random.shuffle(cards)

    result = []

    for i in range(num_of_player):
        player = {f"p{i+1}": cards[i*3:(i+1)*3]}
        result.append(player)

    return result

players = shuffle_for_flash_game(4)
print(players)

