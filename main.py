import random

# List of predefined words
words = ["python", "college", "computer", "student", "program"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of wrong guesses allowed
attempts = 6

print("========== HANGMAN GAME ==========")

while attempts > 0:

    display_word = ""

    # Show guessed letters and hide others
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the player has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct or incorrect guess
    if guess in word:
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong guess!")
        print("Remaining attempts:", attempts)

# If attempts become zero
if attempts == 0:
    print("\nGame Over!")
    print("The word was:", word)