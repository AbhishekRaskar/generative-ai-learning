"""Day 12 practice: list comprehensions."""

# TODO 1: Create a list named numbers containing 1 through 5.
numbers = [1, 2, 3, 4, 5]

# TODO 2: Create doubled with a list comprehension that doubles every number.
doubled = [num * 2 for num in numbers]

# TODO 3: Create even_numbers with a list comprehension that keeps only even numbers.
even_numbers = [num for num in numbers if num % 2 == 0]

# TODO 4: Print both new lists.
print(doubled)
print(even_numbers)

# TODO 5: Create languages and lengths containing the length of each language name.
languages = ["Python", "JavaScript", "Java", "C++"]
lengths = [len(lang) for lang in languages]

# TODO 6: Print lengths.
print(lengths)
