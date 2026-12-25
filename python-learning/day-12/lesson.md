# Day 12: List Comprehensions

Python list comprehensions provide a compact way to create lists by applying an
expression to items from another iterable.

## JavaScript example

```javascript
const numbers = [1, 2, 3, 4, 5];

const doubled = numbers.map((number) => number * 2);
const evenNumbers = numbers.filter((number) => number % 2 === 0);

console.log(doubled);
console.log(evenNumbers);
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a list named `numbers` containing `1` through `5`.
2. Create `doubled` with a list comprehension that doubles every number.
3. Create `even_numbers` with a list comprehension that keeps only even
   numbers.
4. Print both new lists.
5. Create `lengths` from `["Python", "JavaScript", "C++"]` containing the
   length of each language name.
6. Print `lengths`.

## Python syntax

```python
numbers = [1, 2, 3, 4, 5]

doubled = [number * 2 for number in numbers]
even_numbers = [number for number in numbers if number % 2 == 0]

print(doubled)
print(even_numbers)

languages = ["Python", "JavaScript", "C++"]
lengths = [len(language) for language in languages]
print(lengths)
```

Important points:

- The basic comprehension form is
  `[expression for item in iterable]`.
- An optional `if` at the end filters items.
- Comprehensions do not change the original list.
- `len(value)` returns the number of characters or items in a value.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-12\task.py
```
