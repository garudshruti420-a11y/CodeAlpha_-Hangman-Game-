import random

words = ["python", "java", "hangman", "computer", "program"]
chosen_word = random.choice(words)

display = ["_" for _ in chosen_word]

lives = 6
guessed_letters = []

hangman_stages = [
"""
  -----
  |   |
      |
      |
      |
      |
---------
""",
"""
  -----
  |   |
  O   |
      |
      |
      |
---------
""",
"""
  -----
  |   |
  O   |
  |   |
      |
      |
---------
""",
"""
  -----
  |   |
  O   |
 /|   |
      |
      |
---------
""",
"""
  -----
  |   |
  O   |
 /|\  |
      |
      |
---------
""",
"""
  -----
  |   |
  O   |
 /|\  |
 /    |
      |
---------
""",
"""
  -----
  |   |
  O   |
 /|\  |
 / \  |
      |
---------
"""
]

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.\n")

while lives > 0 and "_" in display:

    print(hangman_stages[6 - lives])
    print("Word:", " ".join(display))
    print("Guessed letters:", ", ".join(guessed_letters))

    guess = input("\n👉 Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single letter!")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print("✅ Correct guess!")
        for position in range(len(chosen_word)):
            if chosen_word[position] == guess:
                display[position] = guess
    else:
        lives -= 1
        print("❌ Wrong guess!")
        print("Lives left:", lives)

    print("\n------------------------\n")

if "_" not in display:
    print("🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print(hangman_stages[6])
    print("💀 Game Over! The word was:", chosen_word)

