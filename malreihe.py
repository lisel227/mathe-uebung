#!/usr/bin/python3

import random

n_problem = 30
score = 0
for i in range(n_problem):
    print(f'\n{"-"*10}{i}{"-"*10}')
    x = random.randrange(3,10)
    y = random.randrange(3,10)
    res = input(f'{x} x {y} = ?\n')
    try:
        if int(res) == x*y:
            print('\U0001F44D')
            score += 1
        else:
            print('\U00002639')
    except:
        print('cannot understand the result')

# score = 32
star = '\U00002606 '*int(score*10/n_problem)
print(
    f'You got {score} correct (out of a total of 50).\n'
    f'{star}'
)