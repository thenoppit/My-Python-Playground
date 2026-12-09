import random

def get_values(): 
    secret = random.randint(1, 100)     # generates a random number between 1 and 100 and assigns it to the variable secret
    return secret

secret = get_values()

print("\nIm thinking of a number, try and guess it. ")      # prints im thinking of a number, try and guess it.

guess = 0
attempts = 0
last_changed = 0

while guess != secret:
    guess = int(input("\nTake a guess: "))                               # asks you to take a guess and assigns the input to the variable guess
    attempts += 1                                                        # increments the attempts variable by 1 each time the loop runs
    if attempts - last_changed >= 5 and random.random() <0.2:  
        secret = random.randint(1, 100)
        last_changed = attempts
        print("\nThe secret number has changed! Keep guessing!")         # the random value of the secret number changes every 5 attempts with a 20% chance.
    if attempts >= 100 and random.random() < 0.5:  
        secret = random.randint(1, 100)                                  # generates a new random number between 1 and 100 and assigns it to the variable secret (the secret number has changed!)
    if guess < secret:
        print("\nToo low, try again!")                                   # secret number is greater than the guess, prints too low, try again!
    elif guess > secret:
        print("\nToo high, try again!")                                  # secret number is less than the guess, prints too high, try again!

print(f"\nCongratulations! You guessed the number {secret} correctly in {attempts} attempts!")
print("Thanks for playing the number guessing game!")
print("Game Over.\n")                                        # prints congratulations! you guessed the number correctly in attempts attempts! thanks for playing the number guessing game! game over.
