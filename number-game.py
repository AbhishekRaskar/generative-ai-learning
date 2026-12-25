import random

def guess_game():
    lucky_num = random.randint(1,50)
    while True:
        user_num = int(input("Guess your number : "))

        if lucky_num == user_num:
            print("You won the Game...!")
            break
        elif lucky_num > user_num:
            print("Guessed lucky_num is too low.")
        else:    
            print("Guessed lucky_num is too high.")

    print("Thank you for playing")        


guess_game()    