# Module 7: Advanced Functional Features

## Objectives
- Master **Decorators** to modify function behavior.
- Use **Generators** for memory-efficient data processing.
- Understand **Context Managers** and the `with` statement.

## 1. Decorators
Decorators allow you to "wrap" another function to extend its behavior without permanently modifying it.

```python
def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}")
        return func(*args, **kwargs)
    return wrapper

@debug
def add(a, b):
    return a + b

add(5, 3)
```

## 2. Generators
Generators allow you to iterate over large datasets without loading everything into memory.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for i in countdown(5):
    print(i)
```

## 3. Context Managers
Used for resource management (like files or database connections).

```python
from contextlib import contextmanager

@contextmanager
def simple_open(filename):
    print(f"Opening {filename}")
    f = open(filename, 'w')
    try:
        yield f
    finally:
        print(f"Closing {filename}")
        f.close()
```

## Exercises
1. Create a `@timer` decorator that prints how long a function takes to execute.
2. Write a generator that yields infinite prime numbers.
3. Create a context manager that changes the current working directory and changes it back when done.
