#!/usr/bin/python3

import random

zeichen = ["+","-"]
nr_rech = 15
score = 0
for i in range(nr_rech):
    print(f'\n{"-"*10}{i+1}{"-"*10}')
    x = random.randrange(0,20)
    y = random.randrange(0,15)
    z = random.choice(zeichen)

    if x <y and z == "-":
        x, y = y,x

    res = input(f'{x} {z} {y} = ')
    
    try:
        # if int(res) == x+y:
        if int(res) == eval(f"{x} {z} {y}"):
            print('\U0001F44D')
            score += 1
        else:
            print('\U0001F44E')
    except:
        print('cannot understand the result')

#score = 32
star = '\U00002606'*int(score)
print(
    f'du hast {score} richtig ( von {nr_rech} rechnungen).\n'
    f'{star}'
)
