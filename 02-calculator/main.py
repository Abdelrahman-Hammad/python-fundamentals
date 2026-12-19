def add (numbers):
    result = 0
    for number in numbers:
        result += number
    return result
def subtract (numbers):
    result = numbers[0]
    for number in numbers[1:]:
        result -= number
    return result
def multiply (numbers):
    result = 1
    for number in numbers:
        result *= number
    return result
def divide (numbers):
    result = numbers[0]
    for number in numbers[1:]:
        if number == 0:
            return "Error: Division by zero"
        result /= number
    return result
def read_numbers(prompt):
    while True:
        try:
            return float (input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
while True:
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    choice = input("Enter choice (1/2/3/4/5): ")
    if choice == '5':
        print("Thank you for using the calculator. Goodbye!")
        break
    if choice not in ['1', '2', '3', '4']:
        print("Invalid input. Please enter a valid choice.")
        continue
    try:
      num_count = int(input("How many numbers do you want to " + ("add" if choice == '1' else "subtract" if choice == '2' else "multiply" if choice == '3' else "divide") + "? "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
    if num_count < 2:
        print("Please enter at least two numbers.")
        continue
    numbers = [read_numbers(f"Enter number {i+1}: ") for i in range(num_count)]
    if choice == '1':
        print("Result:", add(numbers))
    elif choice == '2':
        print("Result:", subtract(numbers))
    elif choice == '3':
        print("Result:", multiply(numbers))
    else :
        print("Result:", divide(numbers))
                