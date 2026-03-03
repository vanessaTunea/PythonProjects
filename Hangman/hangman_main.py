import random
import hangman_art as art
import hangman_words as words

correct_letters = []
bad_letters = []
game_over = False
lives = 6
unique = list(dict.fromkeys(bad_letters))

def input_check(inp):
    if len(inp)>1 or not isinstance(inp,str) or not inp.isalpha():
        print("Input not valid!")
        return False
    else:
        return True


print(art.logo)

chosen_word = random.choice(words.word_list)
#print(chosen_word)
print(f"Word has {len(chosen_word)} letters")


while not game_over:
    display = ""
    guess = input(f"Guess a letter:  {display} ").lower()

    if not input_check(guess):
        continue
    else:
        pass

    if guess in correct_letters:
        print(f"You've already guessed {guess}")
    elif guess in bad_letters:
        print("Already guessed this one....it was WRONG...i'll spare you this time")

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:

            display += "_"



    if guess not in chosen_word and guess not in unique:
        lives -= 1
        print(art.stages[lives])
        print(f"Lost a life...{lives} remaining")
        bad_letters.append(guess)

        if lives == 0:
            print(f"You lose!    The word was: {chosen_word.upper()}. More luck next time!")
            game_over = True
            continue

    if "_" not in display:
        game_over = True
        print("You won!")

    print(f" {display} ")
    unique = list(dict.fromkeys(bad_letters))
    if len(unique)>0:print(f"Wrong letters used: {unique}")