from icecream import ic
import re, json

LIMIT = {
    'red': 12,
    'green': 13,
    'blue': 14
}

games = [line for line in open('input.txt').read().split('\n') if line]

ic.disable()
ic(games)

def playable(sets: str) -> bool:
    for set in sets.split('; '):
        for cubes in set.split(', '):
            cube_number, cube_color = cubes.split(' ')
            if int(cube_number) > LIMIT[cube_color]:
                return False
            ic(cube_number, cube_color)
    return True


playable_games = 0
for game in games:
    game_name, sets = game.split(': ')
    ic(game_name, sets)
    if playable(sets):
        _, game_id = game_name.split(' ')
        playable_games += int(game_id)

ic.enable()
ic(playable_games)
