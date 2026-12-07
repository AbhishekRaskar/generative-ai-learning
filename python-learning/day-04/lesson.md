# Day 04: `while` Loops

You already know `while` loops from JavaScript. Today you will translate that
knowledge to Python and practice repeating code until a condition changes.

## JavaScript example

```javascript
let number = 1;

while (number <= 5) {
  console.log(number);
  number++;
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Start a counter at `1`.
2. Ask the user for a limit.
3. Convert the limit to a whole number.
4. Use a `while` loop to print the counter while it is less than or equal to
   the limit.
5. Increase the counter by `1` inside the loop.
6. Print `"Loop finished!"` after the loop.

Try limits `5` and `10`.

## Python syntax

```python
limit = int(input("Enter a limit: "))
number = 1

while number <= limit:
    print(number)
    number += 1

print("Loop finished!")
```

Important points:

- `while` is followed by a condition and `:`.
- Python uses indentation for the loop body.
- `number += 1` means `number = number + 1`.
- The counter must change or the loop may run forever.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-04\task.py
```
