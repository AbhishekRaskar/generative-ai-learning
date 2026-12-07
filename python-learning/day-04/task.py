"""Day 04 practice: while loops."""

# TODO 1: Create a counter and start it at 1.
counter = 1
# TODO 2: Ask the user for a limit and save the input as text.
limit = input("Enter the number : ")
# TODO 3: Convert the limit text into a whole number.
limit = int(limit)
# TODO 4: While the counter is less than or equal to limit:
#         - print the counter
#         - increase the counter by 1
while counter <= limit:
    print(counter)
    counter += 1
# TODO 5: Print "Loop finished!" after the loop.
print("Loop finished!")