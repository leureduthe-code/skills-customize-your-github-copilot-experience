# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditions, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game State

#### Description
Initialize the variables and random word needed to run the Hangman game.

#### Requirements
Completed program should:

- Randomly select a word from the predefined `words` list.
- Initialize the list of guessed letters.
- Set the number of incorrect guesses to zero.
- Set `max_incorrect` to an appropriate value for the game.

### 🛠️ Create the Guessing Loop

#### Description
Repeatedly ask the player for a letter and update the game state based on the guess.

#### Requirements
Completed program should:

- Prompt the player to enter one letter per turn.
- Add valid guesses to the list of guessed letters.
- Increase the incorrect guess count when a letter is not in the secret word.
- Display the player's progress using underscores for unrevealed letters, for example: `_ a n g _ a n`.
- Display the number of incorrect guesses remaining after each turn.

### 🛠️ Finish the Game

#### Description
End the game when the player guesses the word or reaches the maximum number of incorrect guesses.

#### Requirements
Completed program should:

- Display a win message and the secret word when the player reveals the complete word.
- Display a lose message and reveal the secret word when the player runs out of attempts.
- Stop the main loop once the game has ended.
