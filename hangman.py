import random

def hangman():
    words = ["apple", "tiger", "chair", "table", "pizza"]
    word = random.choice(words)
    
    guessed_letters = []
    attempts = 6

    print("🎮 Welcome to Hangman Game!")

    while attempts > 0:
        display = ""

        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if "_" not in display:
            print("🎉 You won!")
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter!")

        elif guess in word:
            print("✅ Correct guess!")
            guessed_letters.append(guess)

        else:
            print("❌ Wrong guess!")
            attempts -= 1
            print("Attempts left:", attempts)

    if attempts == 0:
        print("💀 You lost! The word was:", word)

hangman()