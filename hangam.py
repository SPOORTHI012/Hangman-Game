import random

# Small list of 5 predefined words
WORDS = ["python", "coding", "spoorthi ", "programming", "computer"]

def display_hangman(wrong_guesses):
    stages = [
        # 0 wrong
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """,
        # 1 wrong
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        # 2 wrong
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        # 3 wrong
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        # 4 wrong
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        # 5 wrong
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        # 6 wrong - dead
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """,
    ]
    return stages[wrong_guesses]

def hangman():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("\n🎮 Welcome to Hangman!")
    print("Guess the word one letter at a time. You have 6 incorrect guesses.\n")

    while wrong_guesses < max_wrong:
        print(display_hangman(wrong_guesses))

        # Display current word state
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in word
        )
        print(f"Word: {display_word}")
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

        # Check win
        if all(letter in guessed_letters for letter in word):
            print(f"\n🎉 Congratulations! You guessed the word: '{word}'")
            break

        # Get input
        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print(f"⚠️  You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.")

    else:
        print(display_hangman(wrong_guesses))
        print(f"\n💀 Game Over! The word was: '{word}'")

    play_again = input("\nPlay again? (yes/no): ").lower().strip()
    if play_again in ("yes", "y"):
        hangman()
    else:
        print("Thanks for playing! Goodbye! 👋")

if __name__ == "__main__":
    hangman()
