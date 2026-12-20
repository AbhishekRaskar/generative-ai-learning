# Day 13: Exceptions and Safe Input

Python exceptions let a program handle predictable runtime errors instead of
stopping immediately. This is useful when user input may not match the
expected type.

## JavaScript example

```javascript
try {
  const age = Number.parseInt(prompt("Enter age"));

  if (Number.isNaN(age)) {
    throw new Error("Please enter a valid integer");
  }

  console.log(`You entered ${age}`);
} catch (error) {
  console.log(error.message);
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Use `input()` to ask the user for an integer.
2. Convert the input with `int()` inside a `try` block.
3. Print `"You entered <number>"` when conversion succeeds.
4. Use `except ValueError` to print `"Please enter a valid integer."` when
   conversion fails.
5. Add an `else` block that prints `"Input handling complete."` after
   successful conversion.

## Python syntax

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Please enter a valid integer.")
else:
    print(f"You entered {number}")
    print("Input handling complete.")
```

Important points:

- `try` contains code that might raise an exception.
- `except ValueError` handles conversion errors from `int()`.
- `else` runs only when no exception occurs.
- Exceptions do not need to stop the rest of the program.
- For more than one risky operation, convert input before doing arithmetic.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-13\task.py
```
