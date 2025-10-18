# Python number guessing program
import random

low_num = 1
high_num = 10
answer=random.randint(low_num, high_num)
guesses = 0
is_running = True

print("----Python Number Guessing Game----")
print(f"select a number between {low_num} and {high_num}.")

while is_running:
    guess = input("Enter your guess: ")
    if guess.isdigit():
        guess=int(guess)
        guesses += 1
        if guess<low_num or guess>high_num:
            print("That number is out of range")
            print(f"select a number between {low_num} and {high_num}.")
        elif guess < answer:
            print("Too low! Try again!")
        elif guess > answer:
            print("Too high! Try again!")
        else:
            print(f"Correct! The answer was {answer}")
            print(f"Number of guesses: {guesses}")
            is_running = False
    else:
        print("Invalid Guess!")
        print(f"select a number between {low_num} and {high_num}.")
