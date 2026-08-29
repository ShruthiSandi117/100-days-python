import random
from art import logo
print(logo)

def guessAttempt(hard_or_easy):
    randNumber = random.randint(1, 100)
    while hard_or_easy > 0:
        print(f"You have {hard_or_easy} attempts remaining to guess the number.")
        guessNum = int(input("Make a guess:"))
        if guessNum == randNumber:
            return "You won!"
        elif guessNum > randNumber:
            print("Too High.")
        elif guessNum < randNumber:
            print("Too Low.")
        hard_or_easy -= 1
    return "You Lost"

def GuessingNumber():
    print("Welcome to the number guessing game!")
    print("Im thinking of a number between 1 and 100.")
    user_input = input("Choose a difficulty. Type 'easy or 'hard'")
    if user_input == 'hard':
        return guessAttempt(5)
    elif user_input == 'easy':
        return guessAttempt(10)

print(GuessingNumber())
