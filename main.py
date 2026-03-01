import random
from art import logo

print("Welcome to the Number Guessing Game!")
print(logo)
print("\nI'm thinking of a number between 1 and 100")

number = random.randrange(0,100)

def game(n):
    g = int(input("Make a guess: "))
    if g > n:
        print("Too high.")
        return False
    elif g < n:
        print("Too low.")
        return False
    else:
        print(f"You win! the number was {n}")
        return True

# print(f"The number is {number}") # TEST
while True:
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    won = False
    if difficulty == 'easy':
        for live in range(10,0,-1):
            print(f"You have {live} attempts remaining to guess the number.")
            gg = game(number)
            if gg:
                won = True
                break
            elif live != 1:
                print("Guess again.")
        if not won:
            print("You've run out of guesses.")
        break
    elif difficulty == 'hard':
        for live in range(5,0,-1):
            print(f"\nYou have {live} attempts remaining to guess the number.")
            gg = game(number)
            if gg:
                won = True
                break
            elif live != 1:
                print("Guess again.")
        if not won:
            print("You've run out of guesses.")
        break
    else:
        print("Wrong input. Try again!")
        continue
