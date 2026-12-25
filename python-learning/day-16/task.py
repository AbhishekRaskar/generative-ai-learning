"""Day 16 practice: classes and objects."""

# TODO 1: Define a class named Dog.
class Dog:
    def __init__(self, name):
        # TODO 2: Store the supplied name as self.name.
        self.name = name
        

    def bark(self):
        # TODO 3: Return "<name> says woof!".
        return f"{self.name} says woof!"


# TODO 4: Create a Dog named "Milo" and store it in dog.
dog = Dog("Milo")
# TODO 5: Print the dog's name and the result of calling bark().
print(dog.name)
print(dog.bark())