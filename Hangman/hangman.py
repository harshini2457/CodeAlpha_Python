import random

def setup_word_bank():
    """Prompts the user to define the 5-word bank for the game."""
    print("--- Hangman Setup ---")
    print("Please enter 5 words to build the game's word bank.")
    word_bank = []
    
    while len(word_bank) < 5:
        word = input(f"Enter word {len(word_bank) + 1}: ").strip().upper()
        if word.isalpha():
            word_bank.append(word)
        else:
            print("Please enter a valid word containing only letters.")
            
    return word_bank

def play_hangman(word_bank):
    """Handles the core game loop and logic."""
    secret_word = random.choice(word_bank)
    guessed_letters = []
    incorrect_guesses = 0
    max_guesses = 6
    
    print("\n" + "="*30)
    print("    HANGMAN GAME START")
    print("="*30)
    
    while incorrect_guesses < max_guesses:
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print(f"\nWord to guess: {' '.join(display_word)}")
        print(f"Remaining incorrect guesses allowed: {max_guesses - incorrect_guesses}")
        
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the exact word.")
            break
            
        guess = input("Guess a single letter: ").strip().upper()
        
        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input. Please enter exactly one letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try a new one!")
            continue
            
        guessed_letters.append(guess)
        
        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Incorrect guess.")
            incorrect_guesses += 1
            
    if incorrect_guesses == max_guesses:
        print(f"\nGame Over! You reached the limit of 6 incorrect guesses.")
        print(f"The secret word was: {secret_word}")

if __name__ == "__main__":
    words = setup_word_bank()
    
    play_hangman(words)