import random
play = 'yes'
while play == 'yes':
    secret = random.randint(1, 100)
    guess = int(input('خمني الرقم من 1 حتى 100: '))
    tries = 1
    while guess != secret and tries < 10:
        if guess < secret:
            print('الرقم أكبر من هادا')
        else:
            print('الرقم أصغر من هادا')
        guess = int(input('عاودي خمني: '))
        tries = tries + 1
    if guess == secret:
        print('برافو، لقيتيه في', tries, 'محاولات')
        if tries <= 3:
            print('ممتاز، نتي ذكية')
        elif tries <= 10:
            print('مزيان')
    else:
        print('خسرتي، الرقم كان', secret)
    play = input('واش بغيتي تلعبي مرة أخرى؟ yes / no: ')
print('صافي، بسلامة')
