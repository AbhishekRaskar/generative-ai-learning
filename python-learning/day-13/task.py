"""Day 13 practice: exceptions and safe input."""

# TODO 1: Ask the user for an integer inside int().
try:
    number = int(input("Enter a number: "))
except ValueError:
    # TODO 2: Print "Please enter a valid integer.".
    print("Please enter a valid integer.")
else:
    # TODO 3: Print "You entered <number>".
    print(f"You entered {number}")
    # TODO 4: Print "Input handling complete.".
    print("Input handling complete.")
