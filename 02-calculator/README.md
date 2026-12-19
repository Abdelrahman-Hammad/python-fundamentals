Calculator

A command-line calculator written in Python. You pick an operation, say how many numbers you want to use, enter them one by one, and it prints the result. Then it goes back to the menu until you choose Exit.

How to run

You need Python 3 installed. From this folder, run:

py main.py

(On Mac or Linux use python3 main.py.)

Example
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
Enter choice (1/2/3/4/5): 2
How many numbers do you want to subtract? 3
Enter number 1: 10
Enter number 2: 3
Enter number 3: 2
Result: 5.0
Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit
Enter choice (1/2/3/4/5): 4
How many numbers do you want to divide? 2
Enter number 1: 10
Enter number 2: 0
Result: Error: Division by zero
How it works
Each operation (add, subtract, multiply, divide) is a function that takes a list of numbers and loops over it.
subtract and divide start from the first number and apply the operation with each of the others in order.
read_numbers keeps asking for the same number until the user types a valid one, using try / except ValueError.
A while True loop shows the menu again after every calculation, and break ends the program when the user chooses 5.
A wrong menu choice, a count that is not a whole number, or a count below 2 is rejected with a message, and the program goes back to the menu with continue.
Dividing by zero returns an error message instead of crashing.
What I learned
How to store several values in a list, build it with append or a list comprehension, and loop over it with for.
How slicing works: numbers[0] is the first item and numbers[1:] is everything after it.
Why multiply starts its result at 1 and not 0.
A return inside a loop leaves the whole function, which I used to stop divide at the first zero.
Checking for bad input before asking more questions makes the program easier to use, so the wrong-choice check comes first.
A break has to be indented inside its if. When mine was one level out, the program exited after the first choice every time.