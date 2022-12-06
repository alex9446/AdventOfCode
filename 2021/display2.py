INPUT = 'be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb fdgacbe cefdb cefbgd gcbe'.split(' ')

know = dict((len(value), set(value)) for value in INPUT if len(value) in [2,3,4,7])

# print(know)

uno=know[2]
quattro=know[4]
sette=know[3]
otto=know[7]

fragment={}
fragment[1]=sette-uno
fragment[24]=quattro-sette


cinque
due
tre
nove
sei
zero
