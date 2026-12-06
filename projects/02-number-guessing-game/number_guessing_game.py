
# ==========================================
# Coding Clueless Telugu
# 30 Days Python Series - Day 14
# Mini Project 02 - Number Guessing Game
# Clueless Today, Coder Tomorrow!
# ==========================================

import random

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Guess a number: "))
    attempts += 1

    if guess < secret:
        print("Too Low!")

    elif guess > secret:
        print("Too High!")

    else:
        print("Correct!")
        print("Attempts:", attempts)
        break
