# Day 09: Sets and Membership

Python sets store unique values and are useful for membership checks and
removing duplicates. They are comparable to JavaScript's `Set`.

## JavaScript example

```javascript
const fruits = new Set(["apple", "banana", "apple"]);

fruits.add("orange");
console.log(fruits.has("banana"));
console.log(fruits.size);

for (const fruit of fruits) {
  console.log(fruit);
}
```

## Your task

Open `task.py` and complete the TODOs:

1. Create a set containing `"apple"`, `"banana"`, and `"apple"`.
2. Print the set.
3. Add `"orange"` to the set.
4. Check whether `"banana"` is in the set using `in`.
5. Print the number of set items using `len()`.
6. Loop through the set and print every fruit.

## Python syntax

```python
fruits = {"apple", "banana", "apple"}
print(fruits)

fruits.add("orange")
print("banana" in fruits)
print(len(fruits))

for fruit in fruits:
    print(fruit)
```

Important points:

- Sets use curly braces: `{}`.
- Sets remove duplicate values.
- `add()` adds a value.
- `in` checks membership and produces `True` or `False`.
- Set iteration order is not guaranteed.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-09\task.py
```
