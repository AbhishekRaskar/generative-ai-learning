# Day 07: Python Functions

You already know JavaScript functions. Python uses the `def` keyword and
indentation, and it can return values with `return`.

## JavaScript example

```javascript
function greet(name) {
  return `Hello, ${name}!`;
}

const message = greet("Abhi");
console.log(message);
```

## Your task

Open `task.py` and complete the TODOs:

1. Define a function named `greet` that accepts `name`.
2. Return `"Hello, " + name + "!"` from the function.
3. Ask the user for their name.
4. Call `greet()` with the entered name.
5. Print the returned message.

## Python syntax

```python
def greet(name):
    return f"Hello, {name}!"

name = input("Enter your name: ")
message = greet(name)
print(message)
```

Important points:

- `def` defines a function.
- A function's parameters are listed inside parentheses.
- Indentation defines the function body.
- `return` sends a value back to the caller.
- Calling a function executes it and replaces the call with its return value.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-07\task.py
```
