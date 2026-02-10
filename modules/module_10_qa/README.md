# Module 10: Testing & Quality Assurance

## Objectives
- Learn to write unit tests with **pytest**.
- Use **Mocking** to isolate code during testing.
- Implement **Logging** for production debugging.

## 1. Unit Testing with pytest
Pytest is the industry standard for testing Python code.

```python
# calculator.py
def add(a, b):
    return a + b

# test_calculator.py
import pytest
from calculator import add

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
```

## 2. Mocking
Mocking allows you to replace complex dependencies (like APIs or databases) with dummy objects.

```python
from unittest.mock import Mock

# Mocking an API client
api_client = Mock()
api_client.get_user.return_value = {"id": 1, "name": "Test User"}

def get_username(client):
    user = client.get_user()
    return user["name"]

assert get_username(api_client) == "Test User"
```

## 3. Logging
Never use `print()` for production errors. Use the `logging` module.

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        logger.error("Attempted to divide by zero!")
```

## Exercises
1. Write a full test suite for a `BankAccount` class using pytest fixtures.
2. Use `unittest.mock` to test a function that downloads data from a URL without actually making a network request.
