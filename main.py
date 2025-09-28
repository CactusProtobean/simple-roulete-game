import random

start_money = 100
tries = 10


def roulette():
    choice = int(input('guess a number from 1 to 6: '))
    ball = random.randint(1, 6)
    print('roulette choice: ', ball)
    print('your choice: ', choice)
    if choice == ball:
        return True
    else:
        return False


def finish(coins):
    print('you have some money left :) : ', coins)
    if coins >= 25:
        problem = input('play again? [y/n]')
        if problem == 'y':
            gambling(10, coins)
        else:
            exit()


def gambling(deal, money):
    while deal > 0:
        guess = roulette()
        deal = deal - 1
        if guess:
            money = money + 50
        else:
            money = money - 25
        print('current money: ', money)
        if money <= 0:
            print('you lost all the money')
            exit()
    finish(money)


print('welcome to a simplified roulette game')
print('you start with a 100 space bucks')
print('guess the nuber and win')
print('you have 10 tries in total or until the money runs dry')
print('guess coret - win 50, guess wrong you will lose - 25')
print('have fun ;)')

gambling(tries, start_money)
