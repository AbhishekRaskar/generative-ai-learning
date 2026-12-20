# Day 15: File Input and Output

Python can read and write text files with `open()`. Context managers keep file
handling safe by closing the file automatically.

## JavaScript example

```javascript
import fs from "node:fs";

fs.writeFileSync("notes.txt", "Learn Python\n");
fs.appendFileSync("notes.txt", "Practice every day\n");
console.log(fs.readFileSync("notes.txt", "utf8"));
```

## Your task

Open `task.py` and complete the TODOs:

1. Open `notes.txt` in write mode and write `"Learn Python\n"`.
2. Open `notes.txt` in append mode and append `"Practice every day\n"`.
3. Open `notes.txt` in read mode and store its content in `content`.
4. Print `content`.
5. Use `with open(...)` blocks for all file operations.

## Python syntax

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learn Python\n")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Practice every day\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

Important points:

- `"w"` creates or replaces the file.
- `"a"` adds text to the end without removing existing content.
- `"r"` reads the file.
- `encoding="utf-8"` makes text encoding explicit.
- A `with` block closes the file automatically.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-15\task.py
```
