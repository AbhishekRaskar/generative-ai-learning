# Day 02: Conditions and Comparisons

You already know conditions from JavaScript. Today you will translate that
knowledge to Python's syntax and learn how indentation replaces braces.

## JavaScript example

```javascript
const age = Number(prompt("How old are you?"));

if (age < 13) {
  console.log("You are a child.");
} else if (age < 18) {
  console.log("You are a teenager.");
} else {
  console.log("You are an adult.");
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Ask the user how old they are.
2. Convert the answer into a whole number.
3. Use `if`, `elif`, and `else` to identify the age group.
4. Print the matching message.

Use these rules:

- Age less than 13: `"You are a child."`
- Age from 13 to 17: `"You are a teenager."`
- Age 18 or older: `"You are an adult."`

Try ages `12`, `15`, and `20`.

## Python syntax

Python conditions do not use parentheses or braces:

```python
age = int(input("How old are you? "))

if age < 13:
    print("You are a child.")
elif age < 18:
    print("You are a teenager.")
else:
    print("You are an adult.")
```

Important points:

- Python uses `:` after `if`, `elif`, and `else`.
- The code inside each condition must be indented.
- `elif` means "else if".
- In Python, booleans are `True` and `False`.

Common comparison operators:

| Python | Meaning |
|---|---|
| `<` | less than |
| `<=` | less than or equal to |
| `>` | greater than |
| `>=` | greater than or equal to |
| `==` | equal to |
| `!=` | not equal to |

Use `==` for comparisons, not `=`.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-02\task.py
```
