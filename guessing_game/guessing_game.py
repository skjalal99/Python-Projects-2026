
# PROJECT 2: NUMBER GUESSING GAME

# Step 1: Import random module
import random

# Step 2: Generate a random number
secret_number = random.randint(1, 100)

# Step 3: Initialize attempts
attempts = 0

# Step 4: Display welcome message
print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

# Step 5: Start the game loop
while True:

    # Get user input
    guess = int(input("Enter your guess: "))

    # Increase attempt counter
    attempts += 1

    # Check user's guess
    if guess < secret_number:

        print("Too low! Try a higher number.")

    elif guess > secret_number:

        print("Too high! Try a lower number.")

    else:

        print("Congratulations! You guessed correctly!")

        print("Secret Number:", secret_number)

        print("Total Attempts:", attempts)

        # Stop the game
        break
