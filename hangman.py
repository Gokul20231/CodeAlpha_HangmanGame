import random

word_list = [
    "python",
    "computer",
    "keyboard",
    "monitor",
    "program"
]

secret_word = random.choice(word_list)

guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("===================================")
print("        WELCOME TO HANGMAN        ")
print("===================================")
print("Guess the hidden word letter by letter.")
print("You can make only 6 wrong guesses.\n")

while incorrect_guesses < max_incorrect_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nCurrent Word:")
    print(display_word)

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly!")
        break

    user_guess = input("\nEnter a letter: ").lower()

    if len(user_guess) != 1 or not user_guess.isalpha():
        print("❌ Please enter only ONE alphabet letter.")
        continue

    if user_guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(user_guess)

    if user_guess in secret_word:
        print("✅ Correct Guess!")
    else:
        incorrect_guesses += 1
        remaining = max_incorrect_guesses - incorrect_guesses

        print("❌ Wrong Guess!")
        print("Remaining Chances:", remaining)

if incorrect_guesses == max_incorrect_guesses:
    print("\n💀 GAME OVER!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
