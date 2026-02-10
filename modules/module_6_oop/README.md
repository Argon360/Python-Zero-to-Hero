# Module 6: Object-Oriented Programming (OOP)

## Objectives
- Understand Classes and Objects.
- Use `__init__` (constructors).
- Principles of Inheritance.

## Content
```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"
```

## Exercise
Design a `BankAccount` class with attributes `owner` and `balance`, and methods `deposit` and `withdraw`. Ensure that `withdraw` does not allow the balance to go below zero.

[Go to Exercise](./exercises/bank.py)
