import random
from art import logo

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

def guess_no_info(g_n):
    if g_n > computer_choice:
        print("Too high!")
    if g_n < computer_choice:
        print("Too low!")
    if g_n == computer_choice:
        print(f"You got it! The answer was {computer_choice}.")



difficulty_type = input("Choose a difficulty. Type 'easy' or 'hard': \n").lower()

computer_choice = random.randint(1, 100) # Global variable for guess_no_info() function.
# guess_no = int(input("Make a guess: "))
print(f"Computer choice: {computer_choice}")

is_game_over = False

# For difficulty level.
if difficulty_type == "easy":
    attempts = 10
    while not is_game_over:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess_no = int(input("Guess the number: "))
        attempts -= 1
        guess_no_info(guess_no)
        if guess_no == computer_choice:
            is_game_over = True
        if attempts == 0:
            print("You've run out of guesses. Refresh the page to run again.")
            is_game_over = True


else:
    attempts = 5
    while not is_game_over:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess_no = int(input("Guess the number: "))
        attempts -= 1
        guess_no_info(guess_no)
        if guess_no == computer_choice:
            is_game_over = True
        if attempts == 0:
            print("You've run out of guesses. Refresh the page to run again.")
            is_game_over = True






















