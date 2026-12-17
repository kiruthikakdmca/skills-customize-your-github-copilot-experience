# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman game using Python strings, loops, conditionals, user input, and random selection.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create the initial game state using the provided starter code and a list of possible words.

#### Requirements
Completed program should:

- Randomly select a secret word from a predefined list
- Initialize the guessed letters
- Initialize the incorrect guess count
- Set a maximum number of incorrect guesses

### 🛠️ Run the Guessing Game

#### Description
Implement a game loop that lets the player guess letters and updates the hidden word's progress.

#### Requirements
Completed program should:

- Prompt the player to enter a letter
- Display the current progress using underscores for unguessed letters
- Track and display the number of incorrect guesses remaining
- Continue until the word is guessed or the player runs out of attempts

### 🛠️ End the Game

#### Description
Display a clear message that tells the player whether they won or lost.

#### Requirements
Completed program should:

- Display a win message when the secret word is fully guessed
- Display a lose message when all attempts are exhausted
- Reveal the secret word when the player loses
