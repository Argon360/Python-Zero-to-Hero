# Module 5: File I/O & Exceptions

## Objectives
- Read from and write to text files.
- Use `with` statements for resource management.
- Handle exceptions using `try/except` blocks.

## Content
```python
try:
    with open("data.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("File not found!")
```

## Exercise
Create a program that reads a list of names from a file named `names.txt` and writes them into a new file `greeted_names.txt`, each prefixed with "Hello, ".

[Go to Exercise](./exercises/file_ops.py)
