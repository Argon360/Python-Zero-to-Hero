# Module 8: Advanced OOP

## Objectives
- Use **Magic Methods** (Dunder methods).
- Implement **Abstract Base Classes (ABCs)**.
- Understand **Property Decorators**.

## 1. Magic Methods
Dunder (Double Under) methods allow your objects to interact with Python's operators.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2) # Uses __add__
```

## 2. Abstract Base Classes
Define a blueprint for other classes to ensure they implement specific methods.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side
```

## 3. Properties
Use `@property` for getter/setter logic that looks like attribute access.

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0: raise ValueError("Radius cannot be negative")
        self._radius = value
```

## Exercises
1. Create a `Book` class that supports the `len()` function (using `__len__`) and can be compared using `==` (using `__eq__`).
2. Implement a Plugin system using ABCs where every plugin must have a `run()` method.
