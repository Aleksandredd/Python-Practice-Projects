import random

words = ["python", "computer", "project" "keyboard", "step" "student", "program"]

word = random.choice(words)

hidden = ["_"] * len(word)

attempts = 6

guessed_letters = []

print("===== Hangman =====")

while attempts > 0 and "_" in hidden:

    print("\nWord:", " ".join(hidden))
    print("Remaining attempts:", attempts)

    letter = input("Enter a letter: ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Enter only one letter!")
        continue

    if letter in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(letter)

    if letter in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == letter:
                hidden[i] = letter
    else:
        print("Wrong!")
        attempts -= 1

if "_" not in hidden:
    print("\nCongratulations!")
    print("The word was:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)