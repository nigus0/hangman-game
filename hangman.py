"""Hangman - a console word guessing game."""

import random

MAX_MISTAKES = 6

# ASCII gallows: index = number of mistakes (0 to 6)
STAGES = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]


def load_words(filename="words.txt"):
    """Read the word list and keep only words with 5 or more letters."""
    with open(filename) as file:
        all_words = file.read().split()
    return [word for word in all_words if len(word) >= 5]


def masked_word(word, guessed):
    """Return the word with unguessed letters replaced by underscores."""
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    return display


def play(words):
    """Play one round of Hangman."""
    secret_word = random.choice(words)
    guessed = set()  # letters the player has already tried
    mistakes = 0

    # print("DEBUG:", secret_word)  # uncomment to test

    while mistakes < MAX_MISTAKES:
        print(STAGES[mistakes])
        print("\nWord:", masked_word(secret_word, guessed))
        print("Guessed letters:", ", ".join(sorted(guessed)) or "-")
        print("Attempts left:", MAX_MISTAKES - mistakes)

        guess = input("Guess a letter: ").strip().lower()

        # Input validation: exactly one alphabetic character
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly ONE letter.")
            continue

        # Repeated guesses are not penalised
        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.add(guess)

        if guess in secret_word:
            print("Correct!")
        else:
            mistakes += 1
            print("Wrong!")

        # Victory: every letter of the word has been guessed
        if all(letter in guessed for letter in secret_word):
            print("\n*** YOU WIN! ***")
            print("The word was:", secret_word)
            return

    # Defeat: the loop ended because of too many mistakes
    print(STAGES[MAX_MISTAKES])
    print("\n*** GAME OVER ***")
    print("The word was:", secret_word)


def main():
    """Load the words and keep playing until the player quits."""
    words = load_words()
    print("Welcome to Hangman!")

    while True:
        play(words)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()