# Calculator

A command-line calculator built with Python. It supports addition, subtraction, multiplication, and division. You choose an operation, enter the numbers, and the program shows the result. It keeps running until you choose Exit.

## Features

- Addition, subtraction, multiplication, and division.
- Calculations using multiple numbers.
- Input validation.
- Handles division by zero.
- Returns to the menu after each calculation.

## Requirements

- Python 3

## How to Run

Open the project folder in the terminal and run:

bash
py main.py


On Mac or Linux:

bash
python3 main.py


## Example

text
Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit

Enter choice (1/2/3/4/5): 1
How many numbers do you want to add? 3
Enter number 1: 2
Enter number 2: 3
Enter number 3: 4
Result: 9.0

Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit

Enter choice (1/2/3/4/5): 5
Thank you for using the calculator. Goodbye!


## How It Works

Each operation has its own function. The functions take a list of numbers and use loops to calculate the result.

- add() adds all the numbers.
- subtract() starts with the first number and subtracts the others.
- multiply() multiplies all the numbers.
- divide() divides the first number by the others and checks for division by zero.
- read_numbers() asks the user to enter a number and checks if the input is valid.

The program uses a while loop to keep showing the menu. It uses break to exit and continue to return to the menu when the input is invalid.

## What I Learned

- Using functions to organize code.
- Working with lists and list comprehensions.
- Using for loops to process multiple numbers.
- Understanding list slicing, especially numbers[1:].
- Why multiplication starts with `1` instead of `0`.
- How `return`, `break`, and `continue` work.
- Handling invalid input using `try` and `except`.
