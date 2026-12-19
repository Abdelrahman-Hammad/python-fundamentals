import random 
secret_number = random.randint(1, 100)
print("Welcome to the Number Guessing Game!")
#print(f"Shh, the secret number is {secret_number}")
attempts = 0
while True:
    try:
       guess = int(input("Guess a number between 1 and 100: "))
    except ValueError:  
       print("Invalid input. Please enter a valid integer.")   
       continue 
    attempts += 1
    if guess < secret_number:
      print("Too low! Try again.")
    elif guess > secret_number:
      print("Too high! Try again.")
    else:
      print(f"Congratulations! You've guessed the secret number {secret_number} in {attempts} attempts.")
      break