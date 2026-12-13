"""Day 09 practice: sets and membership."""

# TODO 1: Create a set containing "apple", "banana", and "apple".
mySet = set(["apple","banana","apple"])
# TODO 2: Print the set.
print(mySet)
# TODO 3: Add "orange" to the set.
mySet.add("orange")
# TODO 4: Check whether "banana" is in the set using in.
print("banana" in mySet)
# TODO 5: Print the number of set items using len().
print(len(mySet))
# TODO 6: Loop through the set and print every fruit.
for fruit in mySet:
    print(fruit)