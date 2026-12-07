"""Day 03 practice: for loops and range()."""

# TODO 1: Ask the user how many numbers to print and save the input as text.
limit = input("How many numbers? ")

# TODO 2: Convert the limit text into a whole number.
limit = int(limit)
# TODO 3: Use a for loop and range() to print 1 through limit.
for n in range(1, limit + 1):
    print(n)
# TODO 4: Print "Finished!" after the loop.
print("Finished!")