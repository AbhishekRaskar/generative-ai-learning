# Day 01: Input, Type Conversion, and f-Strings

You already know variables, conditions, and loops, so we will build on that
instead of repeating it. Today you will learn how Python reads input and how to
turn typed text into a number.

## JavaScript example

In JavaScript, you might use `prompt()` to ask for a value and `Number()` to
convert it before doing math:

```javascript
const name = "Abhi";
const language = "Python";
const age = Number(prompt("How old are you?"));
const ageNextYear = age + 1;

console.log(`Hi, ${name}! You are learning ${language}. Next year you'll be ${ageNextYear}.`);
```

## Your task

Your `task.py` already has your `name` and `language` variables. Keep them.
Complete the TODOs to:

1. Ask how old the user is and save the answer.
2. Convert the answer into a whole number.
3. Calculate how old they will be next year.
4. Print the greeting shown in the JavaScript example, using an f-string.

If you enter `25`, the last part of the output should say:

```text
Next year you'll be 26.
```

## Python ideas to use

- `input("Question: ")` asks a question in the terminal. It always gives back
  text, even when the user types digits.
- `int(value)` converts text such as `"25"` into the number `25`.
- An f-string begins with `f` before the quote. Put variable names inside
  curly braces, for example `{age_next_year}`.
- You already know variables; notice that Python assigns them with `=` and
  does not use `const` or `let`.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-01\task.py
```

Try it with a few different ages. Be ready to explain why converting the input
to an integer is needed before adding `1`.
