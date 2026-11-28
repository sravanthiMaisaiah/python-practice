import random

secret_number = random.randint(1, 10)

for attempt in range(1, 4):
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == secret_number:
        print("Congratulations! You guessed correctly!")
        break
    else:
        print("Wrong guess! Try again.")

if guess != secret_number:
    print("The correct number was:", secret_number)
