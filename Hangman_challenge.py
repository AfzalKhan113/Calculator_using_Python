import random
import hangman_words
import hangman_art

print(hangman_art.logo)
word_list = hangman_words.word_list
chosen_word = random.choice(word_list)
print(chosen_word)

lives = 6

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess:",placeholder)

corrected_letters = []

game_over = False
while not game_over:
    print(f"**************************** {lives}/6 LIVES LEFT****************************")
    guess = str(input("Guess the letters: "))
    if guess in corrected_letters:
        print("You already guessed that letter!")
    display = ""
    for letter in chosen_word: #aadvark
        if guess == letter:
            display += letter
            corrected_letters.append(guess)
        elif letter in corrected_letters:
            display += letter
        else:
            display += "_"
        
    print("guessed letters: " + display)
    if guess not in chosen_word:
        print(f"You guessed {guess} wrong letter which is not in the word. You lose a life!")
        lives -= 1
        if lives == 0:
            print(f"***********************IT WAS{chosen_word}! YOU LOSE**********************")
            game_over = True
    if "_" not in display:
        game_over = True
        print(f"It is {chosen_word} You guessed it")
        print(f"***********************YOU WON!**********************")

    print(hangman_art.stages[lives])

