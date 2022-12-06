rounds = [line for line in open('input.txt').read().split('\n') if line]

ranking={
    'X':1, #sasso
    'Y':2, #carta
    'Z':3  #forbice
}

conv={
    'A':'X',
    'B':'Y',
    'C':'Z'
}

loss={
    'A':'Z',
    'B':'X',
    'C':'Y'
}
win={
    'A':'Y',
    'B':'Z',
    'C':'X'
}

def draw(oppo,ends):
    if ends == 'X':
        return loss[oppo]
    if ends == 'Z':
        return win[oppo]
    return conv[oppo]

def battle(oppo,you):
    if conv[oppo] == you:
        return 3
    if (oppo == 'A' and you == 'Y') or (oppo == 'B' and you == 'Z') or (oppo == 'C' and you == 'X'):
        return 6
    return 0

score = []

for round in rounds:
    opponent, ends = round.split(' ')
    you = draw(opponent, ends)
    score.append(battle(opponent,you)+ranking[you])

print(sum(score))


# for round in rounds:
#     opponent, you = round.split(' ')
#     score.append(battle(opponent,you)+ranking[you])

# print(sum(score))
