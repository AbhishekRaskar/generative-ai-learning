# Day 14: Modules and Imports

Python modules group reusable code. The standard library already provides
many modules, including `random`, `math`, and `datetime`.

## JavaScript example

```javascript
import { random, floor } from "Math";

const randomNumber = Math.floor(Math.random() * 10) + 1;
console.log(randomNumber);
```

JavaScript uses ES modules or package imports, while Python uses `import`
statements.

## Your task

Open `task.py` and complete the TODOs:

1. Import the `random` module.
2. Import `math` using `import math`.
3. Create a random integer from `1` through `10` and store it in `dice_roll`.
4. Print the random integer.
5. Calculate the square root of `64` and store it in `square_root`.
6. Print the square root.
7. Import only the `pi` value from `math` using `from math import pi`.
8. Print `pi`.

## Python syntax

```python
import random
import math

dice_roll = random.randint(1, 10)
print(dice_roll)

square_root = math.sqrt(64)
print(square_root)

from math import pi
print(pi)
```

Important points:

- `import module` makes the module available through `module.name`.
- `from module import name` imports one value or function directly.
- `random.randint(start, end)` includes both endpoints.
- `math.sqrt(value)` returns a floating-point square root.
- Python modules can be standard library modules or code you create yourself.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-14\task.py
```
