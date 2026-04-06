import random
import os
import time

def main():
    os.system('clear')
    print('Enter the next letter for each letter given.')
    print('You have 1 minute to enter as many as possible or until you get one wrong')
    print('Enter anything to begin (or -1 to go in backwards mode)')
    score, next, lower, upper = 0, 1, 65, 90
    if input() == '-1': #Backwards Gamemode
        next,lower,upper = -1,66,91
    end_time = time.time() + 60
    while time.time() < end_time:
        num = random.randrange(lower,upper) #A-Y or B-Z
        letter, ans = chr(num), chr(num+next)
        print(f'{letter}')
        if ans != input().upper():
            print(f'Incorrect: {ans}')
            break
        score += 1
        os.system('clear')

    print(f'Score: {score}')    

if __name__ == "__main__":
    main()