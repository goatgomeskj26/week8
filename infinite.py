import random

secret_number = random.randint(1, 67)
guess = 0

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 67: "))

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("You guessed correctly!")