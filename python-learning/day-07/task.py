"""Day 07 practice: functions."""

# TODO 1: Define a function named greet that accepts name.
def greet(name):

# TODO 2: Return "Hello, " + name + "!" from the function.
    return (f"Hello, {name}!")
# TODO 3: Ask the user for their name.
name = input("Enter your name : ")
# TODO 4: Call greet() with the entered name.
res = greet(name)
# TODO 5: Print the returned message.
print(res)