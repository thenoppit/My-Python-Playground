import random

def get_values(): 
    secret = random.randint(1, 100)
    return secret

secret = get_values()

print("Im thinking of a number, try and guess it. ")

guess = 0

while guess != secret:
    guess = int(input("Take a guess: "))
    if guess < secret:
        print("Too low, try again!")
    elif guess > secret:
        print("Too high, try again!")

print(f"\nCongratulations! You guessed the number {secret} correctly!")
print("Thanks for playing the number guessing game!")
print("Game Over\n")
