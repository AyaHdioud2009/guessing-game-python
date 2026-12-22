    import random
play = 'yes'
while play == 'yes':
    secret = random.randint(1, 100)
    guess = int(input('Guess the number from 1 to 100: '))
    tries = 1
    while guess != secret and tries < 10:
        if guess < secret:
            print('The number is bigger than that')
        else:
            print('The number is smaller than that')
        guess = int(input('Guess again: '))
        tries = tries + 1
    if guess == secret:
        print('Well done, you found it in', tries, 'tries')
        if tries <= 3:
            print('Excellent, you are smart')
        elif tries <= 10:
            print('Good job')
    else:
        print('You lost, the number was', secret)
    play = input('Do you want to play again? yes / no: ')
print('Goodbye')
