import random

secret_number = random.randint(1, 67)
guess = 0
attempts = 3

while attempts > 0 and guess != secret_number:
    guess = int(input("Guess a number between 1 and 67: "))
    attempts -= 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("You win!")

if guess != secret_number:
    print("Game over! The number was", secret_number)