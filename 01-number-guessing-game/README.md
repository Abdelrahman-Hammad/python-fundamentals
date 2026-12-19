Number Guessing Game

A simple number guessing game I wrote in Python. The computer picks a random number between 1 and 100 and you try to guess it. After each guess it tells you if you were too high or too low, and when you get it right it shows how many attempts it took.

How to run

You need Python 3 installed. From this folder, run:

py main.py

(On Mac or Linux use python3 main.py.)

Example

Welcome to the Number Guessing Game!

Guess a number between 1 and 100: 50

Too high! Try again.

Guess a number between 1 and 100: 20

Too low! Try again.

Guess a number between 1 and 100: 40

Too high! Try again.

Guess a number between 1 and 100: 30

Too high! Try again.

Guess a number between 1 and 100: 25

Too low! Try again.

Guess a number between 1 and 100: 27

Too low! Try again.

Guess a number between 1 and 100: 29

Too high! Try again.

Guess a number between 1 and 100: 28

Congratulations! You've guessed the secret number 28 in 8 attempts.

How it works
random.randint(1, 100) picks the secret number once, before the loop starts.
A while True loop keeps asking for guesses until the player is right, then break ends the game.
try / except ValueError catches input that is not a number (like letters), and continue asks again without counting that attempt.
An attempts counter goes up by one after every valid guess.
What I learned
How a while loop works. The secret number and the attempts counter have to be set before the loop, otherwise they reset on every round.
The difference between break (leave the loop) and continue (jump back to the start of the loop).
How to use try / except. My first version crashed with a ValueError when I typed letters, and catching the error fixed it.
Indentation matters a lot in Python. I had a bug where the game kept asking for a guess forever, and the cause was a few lines indented wrong.
This is my first project on GitHub, so I also learned the basics of Git (init, add, commit, push).
