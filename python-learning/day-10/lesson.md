# Day 10: List Indexing and Slicing

Python lists support indexing and slicing to access individual items or create
a smaller list from a range of items.

## JavaScript example

```javascript
const colors = ["red", "green", "blue", "yellow"];

console.log(colors[0]);
console.log(colors.slice(0, 2));
console.log(colors.slice(1, 3));
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a list named `colors` containing `"red"`, `"green"`, `"blue"`, and
   `"yellow"`.
2. Print the first color using index `0`.
3. Print the last color using index `-1`.
4. Print the first two colors using a slice.
5. Print the two middle colors using a slice.

## Python syntax

```python
colors = ["red", "green", "blue", "yellow"]

print(colors[0])
print(colors[-1])
print(colors[:2])
print(colors[1:3])
```

Important points:

- Indexes start at `0`.
- Negative indexes count backward from the end; `-1` is the last item.
- A slice has the form `items[start:stop]`.
- The start index is included, but the stop index is excluded.
- Omitting the start in `colors[:2]` starts the slice at index `0`.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-10\task.py
```
