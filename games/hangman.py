import random
from words import space_words
word_to_guess = random.choice(space_words)

hangman_art = {0: ("   ",
                                   "   ",
                                   "   "),
                             1: (" o ",
                                   "   ",
                                   "   "),
                             2: (" o ",
                                   " | ",
                                   "   "),
                             3: (" o ",
                                   "/| ",
                                   "   "),
                             4: (" o ",
                                  "/|\\",
                                   "   "),
                              5: (" o ",
                                   "/|\\",
                                   "/  "),
                              6: (" o ",
                                   "/|\\",
                                   "/ \\")}

def hangman():
    wrong_guesses = 0
    guessed = ["_"] * len(word_to_guess)
    while wrong_guesses < 6:
        guess = input("Guess a letter:")
        found = False
        for position, letter in enumerate(word_to_guess):
            if guess in guessed[position]:
                print("you already guessed the letter")
                found = False
                break
            elif guess == letter:
                print(f"Position: {position}")
                guessed[position] = letter
                print(guessed)
                found = True
        if found:
            print("Good guess!")
        else:
            for value in hangman_art[wrong_guesses + 1]:
                 print(value)
            wrong_guesses = wrong_guesses + 1
        if "_" not in guessed:
            print("Congratulations! You won!")
            break
        if wrong_guesses == 6:
            print("no chances left!")
            print(f"The word was: {word_to_guess}")
            break

hangman()
