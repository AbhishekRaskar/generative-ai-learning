# Day 06: Python Dictionaries

You already know JavaScript objects. Python dictionaries store key-value pairs
and use similar ideas with Python-specific syntax.

## JavaScript example

```javascript
const student = {
  name: "Abhi",
  language: "Python",
  level: "Beginner"
};

console.log(student.name);
student.city = "Pune";

for (const [key, value] of Object.entries(student)) {
  console.log(`${key}: ${value}`);
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a dictionary named `student` with:
   - `"name"` set to `"Abhi"`
   - `"language"` set to `"Python"`
   - `"level"` set to `"Beginner"`
2. Print the student's name using the key `"name"`.
3. Add a `"city"` key with the value `"Pune"`.
4. Print the updated dictionary.
5. Loop through the dictionary and print each key and value.

## Python syntax

```python
student = {
    "name": "Abhi",
    "language": "Python",
    "level": "Beginner"
}

print(student["name"])

student["city"] = "Pune"
print(student)

for key, value in student.items():
    print(f"{key}: {value}")
```

Important points:

- Dictionaries use curly braces: `{}`.
- Each item has a key and a value separated by `:`.
- Use brackets and a key to access a value, for example `student["name"]`.
- Add or update an item with `student["city"] = "Pune"`.
- `.items()` gives both the key and value for a loop.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-06\task.py
```
