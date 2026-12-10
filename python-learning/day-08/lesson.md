# Day 08: Tuples and Unpacking

Tuples are ordered collections that are similar to lists but cannot be changed
after creation. Python also allows variables to be unpacked directly from them.

## JavaScript example

```javascript
const coordinates = [10, 20];
const [x, y] = coordinates;

console.log(coordinates);
console.log(x);
console.log(y);
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a tuple named `coordinates` containing `10` and `20`.
2. Print the tuple.
3. Unpack the tuple into variables `x` and `y`.
4. Print `x`.
5. Print `y`.

## Python syntax

```python
coordinates = (10, 20)
print(coordinates)

x, y = coordinates
print(x)
print(y)
```

Important points:

- Tuples use parentheses: `()`.
- A tuple with one item needs a trailing comma: `(10,)`.
- Unpacking assigns each tuple item to a variable.
- Tuples are immutable, so items cannot be replaced or appended.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-08\task.py
```
