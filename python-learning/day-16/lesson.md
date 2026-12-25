# Day 16: Classes and Objects

A class describes a kind of object. An object is an instance of a class and
can store data and provide behavior through methods.

## JavaScript example

```javascript
class Dog {
  constructor(name) {
    this.name = name;
  }

  bark() {
    return `${this.name} says woof!`;
  }
}

const dog = new Dog("Milo");
console.log(dog.name);
console.log(dog.bark());
```

Python uses `__init__()` to initialize each new instance. Methods receive the
instance as their first parameter, conventionally named `self`.

## Your task

Open `task.py` and complete the TODOs:

1. Define a class named `Dog`.
2. Add an `__init__` method that stores the supplied name as `self.name`.
3. Add a `bark` method that returns `"<name> says woof!"`.
4. Create a `Dog` named `"Milo"` and store it in `dog`.
5. Print the dog's name and the result of calling its `bark()` method.

## Python syntax

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says woof!"


dog = Dog("Milo")
print(dog.name)
print(dog.bark())
```

Important points:

- `class` defines a new kind of object.
- `__init__()` runs when a new instance is created.
- `self` refers to the current instance.
- Use `self.name` to store data on an instance.
- Call an instance method with `instance.method()`.

## Run your task

From the repository root in PowerShell:

```powershell
python .\python-learning\day-16\task.py
```
