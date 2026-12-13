# Day 11: String Methods and Formatting

Python strings have methods for changing case, trimming whitespace, splitting
text, and joining values. These methods are useful for cleaning and formatting
user input.

## JavaScript example

```javascript
const name = "  Abhishek  ";
const normalized = name.trim();
const words = "python javaScript".split(" ");

console.log(normalized.toUpperCase());
console.log(normalized.toLowerCase());
console.log(words.join("-"));
console.log(`Hello, ${normalized}!`);
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a variable named `name` containing `"  Abhishek  "`.
2. Remove the leading and trailing spaces using `strip()`.
3. Print the cleaned name in uppercase.
4. Print the cleaned name in lowercase.
5. Create a sentence variable containing `"learn python every day"`.
6. Split the sentence into a list of words.
7. Join the words with `"-"` and print the result.
8. Print a greeting using an f-string.

## Python syntax

```python
name = "  Abhishek  "
clean_name = name.strip()

print(clean_name.upper())
print(clean_name.lower())

sentence = "learn python every day"
words = sentence.split()
print("-".join(words))
print(f"Hello, {clean_name}!")
```

Important points:

- `strip()` removes whitespace from the beginning and end of a string.
- `upper()` and `lower()` change the letter case.
- `split()` divides a string into a list using whitespace by default.
- `"separator".join(list)` combines list items into one string.
- F-strings insert variables into strings using `{variable}`.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-11\task.py
```
