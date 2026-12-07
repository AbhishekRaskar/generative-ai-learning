# Day 03: `for` Loops and `range()`

You already know loops from JavaScript. Today you will learn Python's `for`
loop syntax and the `range()` function.

## JavaScript example

```javascript
const limit = Number(prompt("How many numbers?"));

for (let number = 1; number <= limit; number++) {
  console.log(number);
}

console.log("Finished!");
```

## Your task

Open `task.py` and complete the TODOs:

1. Ask the user how many numbers to print.
2. Convert the answer to a whole number.
3. Print every number from `1` through the entered limit.
4. Print `"Finished!"` after the loop.

Try limits `5` and `10`.

## Python syntax

Python loops use a colon and indentation instead of braces:

```python
limit = int(input("How many numbers? "))

for number in range(1, limit + 1):
    print(number)

print("Finished!")
```

Important points:

- `range(1, limit + 1)` starts at `1` and stops before `limit + 1`.
- A variable such as `number` is created by the `for` loop.
- Code inside the loop must be indented.
- Code after the loop starts with the original indentation level.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-03\task.py
```
