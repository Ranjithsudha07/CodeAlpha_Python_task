import random

words = ["apple", "chair", "python", "river", "music"]


secret_word = random.choice(words)


display = ["_"] * len(secret_word)


guessed_letters = []


lives = 6
wrong_guesses = 0

print("🎮 Welcome to Hangman!")
print("Guess the word:", " ".join(display))


while wrong_guesses < lives and "_" in display:

    guess = input("\nEnter a letter: ").lower()


    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)


    if guess in secret_word:
        print("Correct!")

    
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess! Lives left:", lives - wrong_guesses)

    print("Word:", " ".join(display))
    print("Guessed:", guessed_letters)


if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("\n💀 Game Over! The word was:", secret_word)
