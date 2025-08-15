import random

num=random.randint(1, 100)
while True:
    try:
        guess=int(input('Guess a random number:'))
        if guess > num:
            print('Too high!')
        elif guess< num:
            print ('Too low!')
        else:
            print('Congratulations!')
            break
            
    except ValueError:
        print('Please enter a valid number')        
