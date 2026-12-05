"""Day 02 practice: comparisons and if/elif/else."""

# TODO 1: Ask the user how old they are and save the input as text.
age = input("Enter your age :")
# TODO 2: Convert the age text into a whole number.
age = int(age)
# TODO 3: If age is less than 13, print "You are a child."
if age < 13:
    print("You are a child.")
# TODO 4: If age is from 13 through 17, print "You are a teenager."
elif age >=13 and age <=17:
    print("You are a teenager.")
# TODO 5: If age is 18 or older, print "You are an adult."
else:
    print("You are an adult.")