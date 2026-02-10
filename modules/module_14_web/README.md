# Module 14: Web Development

## Objectives
- Build modern APIs with **FastAPI**.
- Understand **RESTful principles**.
- Handle Request/Response cycles and JSON.

## 1. FastAPI Basics
FastAPI is high-performance and uses Python type hints for automatic validation.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}
```

## 2. Pydantic Models
FastAPI uses Pydantic to define the structure of the data it receives.

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = None
```

## Exercises
1. Create a "To-Do List" API with endpoints to add, view, and delete tasks.
2. Integrate the API with an SQLite database (from Module 13).
