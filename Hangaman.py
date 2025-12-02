import random

# List of possible words
options = ["banana", "python", "football", "interface", "suicide", "england"]

# Select a random word
trial = random.choice(options)
print(trial)

chances = 8  # Number of trials
print("Welcome to the Hangman game!!")

# Create underscores for each letter in the word
guessed = ["_"] * len(trial)
print("Word:", " ".join(guessed))  # Show the hidden word

# List to track guessed letters
guessed_char = []

# Start the guessing loop
while True:
    user_trial = input("Guess a letter: ").lower()

    # Validate input: must be a single letter
    if len(user_trial) != 1 or user_trial.isdigit():
        print("Please enter only a single LETTER!")
        continue

    # Wrong guess
    if user_trial not in trial:
        chances -= 1
        print(f"Wrong guess! You have {chances} chances left.")
        if chances == 0:
            print(f"Sorry you ran out of chances, the word was {trial}.")
            break
        else:
            continue

    # Correct guess
    if user_trial in trial:
        if user_trial not in guessed_char:
            guessed_char.append(user_trial)  # Track guessed letters

            # Update underscores where the letter matches
            for idx, char in enumerate(trial):
                if char == user_trial:
                    guessed[idx] = char

            # Show updated word
            print("Word:", " ".join(guessed))
            print("Good guess!")
        else:
            print("Already guessed! Please try another letter.")
            continue
    if not "_" in guessed :
        print(f"Congratulations you guessed {trial} it right!! ")
        break


















