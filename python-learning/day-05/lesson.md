# Day 05: Python Lists

You already know arrays from JavaScript. Python's lists work similarly, but
use Python-specific methods and zero-based indexes.

## JavaScript example

```javascript
const fruits = ["apple", "banana", "orange"];

fruits.push("mango");
console.log(fruits[0]);
console.log(fruits.length);

for (const fruit of fruits) {
  console.log(fruit);
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a list containing `"apple"`, `"banana"`, and `"orange"`.
2. Add `"mango"` with `append()`.
3. Print the first fruit using index `0`.
4. Print the number of fruits using `len()`.
5. Loop through the list and print every fruit.

## Python syntax

```python
fruits = ["apple", "banana", "orange"]
fruits.append("mango")

print(fruits[0])
print(len(fruits))

for fruit in fruits:
    print(fruit)
```

Important points:

- Python lists use brackets: `[]`.
- Indexes start at `0`.
- `append()` adds an item to the end.
- `len()` returns the number of items.
- A `for` loop can iterate directly over a list.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-05\task.py
```
