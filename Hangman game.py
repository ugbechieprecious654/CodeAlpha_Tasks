import random
import time
words = ["apple", "mango","strawberry", "pineapple", "blueberry", "wallpaper", "epiphany", "epidemic","dermatology", "associates", "photoshoot", "mural", "orange", "banana", "kiwi", "watermelon", "pear", "grape"]
hangman_stages = [
    """
       -----
       |   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
    =========
    """
]
total_score = 0
while True:
    easy_words = ["apple", "mango", "kiwi", "pear", "grape"]
    medium_words = [ "orange", "banana", "strawberry", "pineapple", "blueberry", "epiphany", "epidemic", "mural"]
    hard_words = ["watermelon", "dermatology", "associates", "photoshoot", "wallpaper"]
    print("Choose your difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    difficulty = input("Enter 1, 2 or 3: ")
    if difficulty == "1":
        words = easy_words
        attempts = 8
        time_limit = 90
    elif difficulty == "2":
        words = medium_words
        attempts = 6
        time_limit = 60
    elif difficulty == "3":
        words = hard_words
        attempts = 4
        time_limit = 45
    else:
        print("invalid choice. Please try again.")
        continue
    secret_word = random.choice(words)
    start_time = time.time()
    guessed_letters = []
    wrong_guesses = 0
    hints_left = 1
    print("WELCOME TO THE ULTIMATE WORD CHALLENGE!")
    print("Your mission is to uncover the hidden word.")
    print("Choose wisely. Every wrong guess brings you closer to defeat!")
    print(f"The word has {len(secret_word)} letters.")
    print(f"You have {attempts} guesses to figure out the word.")
    print(f" You have { time_limit} seconds.")
    print("Type 'hint' to reveal a letter. It costs 5 points.")

    while attempts > 0:
        time_used = time.time() - start_time
        time_left = time_limit - time_used
        if time_left <= 0:
            print(" Time up! The word was :" , secret_word)
            print(" Your total score is :", total_score)
            break
        print(f"Time left : { int( time_left) } seconds")
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "-"

        print(display_word)
        guess = input("Guess a letter: ").lower()
        if guess == "hint":
            if hints_left == 0:
                print("No hints left.")
            else:
                hints_left -= 1
                total_score = max( 0, total_score -5 )
                #pick a letter they have not guessed yet
                remaining = [ letter for letter in secret_word if letter not in guessed_letters]
                hint_letter = random.choice(remaining)
                guessed_letters.append(hint_letter)
                print(f" Hint: The word contains '{ hint_letter} ' ")
                print(" Your total score is:", total_score)

        elif len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter.")

        elif guess in guessed_letters:
            print("You have already guessed that letter. Try another one.")

        else:
            guessed_letters.append(guess)

            if guess in secret_word:
                print("Correct guess!")

                if all(letter in guessed_letters for letter in secret_word):
                    print("Congratulations! You Won!")
                    print("The word was:", secret_word)
                    if difficulty == "1":
                        total_score += 10
                    elif difficulty == "2":
                        total_score += 20
                    elif difficulty == "3":
                        total_score += 30
                    print("Your total score is:", total_score)
                    time_used = int( time.time() - start_time)
                    print(f"You finished in {time_used} seconds!")
                    break

            else:
                print("Wrong guess!")
                attempts -= 1
                wrong_guesses += 1
                stage = min(6, wrong_guesses * 6 // ( 8 if difficulty == "1" else 6 if difficulty == "2" else 4)) 
                print(hangman_stages[stage])

        print("Attempts remaining:", attempts)

        if attempts == 0:
            print("Game over! The word was:", secret_word)
            print("Your total score is:", total_score)

    play_again = input("Would you like to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        print("Final score:", total_score)
        break