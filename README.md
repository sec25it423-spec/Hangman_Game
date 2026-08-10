Hangman Game

Description
This project is a simple text-based Hangman Game developed using Python. The player has to guess a hidden word one letter at a time. The game provides six chances to guess the word correctly. If the player guesses all the letters before running out of attempts, they win; otherwise, they lose.

Features
- Randomly selects a word from a predefined list.
- Displays hidden letters using underscores.
- Allows one-letter guesses.
- Limits incorrect guesses to 6.
- Shows win or lose messages.
- Simple console-based interface.

Requirements
- Python 3.x

Project Structure
```
Hangman_game/
│── hangman_game.py
│── README.md
```

How to Run
1. Install Python 3.x.
2. Open the project in Visual Studio Code.
3. Run the `hangman_game.py` file.
4. Enter one letter at a time when prompted.
5. Continue guessing until you either reveal the word or use all six incorrect attempts.

Sample Output
```
Welcome to Hangman!

Word: _ _ _ _ _

Enter a letter: a

Correct Guess!

Word: _ a _ _ _

Enter a letter: e

Wrong Guess!
Attempts Left: 5

Congratulations! You guessed the word!
```

Technologies Used
- Python
- Random Module
- Lists
- Strings
- Loops
- Conditional Statements

Concepts Used
- Random module
- While loop
- If-Else statements
- Lists
- Strings
- User Input

Author
Rohith S