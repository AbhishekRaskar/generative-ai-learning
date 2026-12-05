"""Day 01 practice: input, number conversion, and f-strings."""

# Keep your own values for these variables.
name = "Abhi"
language = "Python"

# TODO 1: Ask the user how old they are and store the input as text.
age = input("Enter your age : ")

# TODO 2: Convert the age text into a whole number.
age = int(age)

# TODO 3: Calculate the user's age next year.
next_year_age = age + 1

# TODO 4: Print the greeting from day-01/lesson.md using an f-string.
print(f"Hi, {name}! You are learning {language}. Next year you'll be {next_year_age}.")
