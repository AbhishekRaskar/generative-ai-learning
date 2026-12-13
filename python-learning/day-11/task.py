"""Day 11 practice: string methods and formatting."""

# TODO 1: Create a name variable containing "  Abhishek  ".
name = "  Abhishek  "
# TODO 2: Remove the leading and trailing spaces using strip().
clean_name = name.strip()
# TODO 3: Print the cleaned name in uppercase.
print(clean_name.upper())
# TODO 4: Print the cleaned name in lowercase.
print(clean_name.lower())
# TODO 5: Create a sentence variable containing "learn python every day".
sentence = "learn python every day"
# TODO 6: Split the sentence into a list of words.
words = sentence.split()
print(words)
# TODO 7: Join the words with "-" and print the result.
print("-".join(words))
# TODO 8: Print a greeting using an f-string.
print(f"Hello, {clean_name}!")