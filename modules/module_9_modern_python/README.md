# Module 9: Modern Python & Typing

## Objectives
- Use **Type Hinting** for better IDE support and safety.
- Simplify data classes with `@dataclass`.
- Use **Pattern Matching** (Python 3.10+).

## 1. Type Hinting
Python is dynamically typed, but type hints make your intentions clear.

```python
def process_items(items: list[int]) -> int:
    return sum(items)
```

## 2. Dataclasses
Reduces boilerplate for classes that primarily store data.

```python
from dataclasses import dataclass

@dataclass
class User:
    id: int
    username: str
    email: str

user = User(1, "argon", "argon@example.com")
print(user) # Auto-generated __repr__
```

## 3. Structural Pattern Matching
A powerful way to handle complex branching logic.

```python
def handle_command(command):
    match command.split():
        case ["quit"]:
            print("Goodbye")
        case ["load", filename]:
            print(f"Loading {filename}")
        case ["move", x, y] if int(y) > 0:
            print(f"Moving to {x}, {y}")
        case _:
            print("Unknown command")
```

## Exercises
1. Refactor a complex dictionary-based data structure into nested Dataclasses with type hints.
2. Write a function that uses `match/case` to parse a custom mini-language for a calculator.
