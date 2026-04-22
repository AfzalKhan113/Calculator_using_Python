import random
import hangman_words
import hangman_art
print(hangman_art.logo)
chosen_word = random.choice(hangman_words.word_list)
stages = hangman_art.stages
placeholder = "_" * len(chosen_word)
print("Word to Guess: " + placeholder)
lives = 6
store_letters = []
game_over = False
while not game_over:
    guess = input("Guess a letter: ").lower()
    if guess in store_letters:
        print(f"You already Guessed {guess}. Currently store letter: {','.join(store_letters)}")
        continue
    store_letters.append(guess)
    display = ""
    for letter in chosen_word:
        if letter in store_letters:
            display += letter
        else:
            display += "_"
    print(f"Word to Guess: " + display)
    print(f"Guessed letters so far: {','.join(store_letters)}")
    if guess not in chosen_word:
        print(f"Letter {guess} is not in the Chosen Word, You Lose a Life!" )
        lives -= 1
        if lives == 0:
            print(f"IT WAS {chosen_word}! YOU LOSE")
            print("Game Over")
            game_over = True
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    print(stages[lives])
    if "_" not in display:
        print("****************************YOU WIN****************************")
        game_over = True
    