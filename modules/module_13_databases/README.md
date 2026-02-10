# Module 13: Database Engineering

## Objectives
- Interact with **SQLite** using the standard library.
- Understand **Object-Relational Mapping (ORM)** with SQLAlchemy.
- Design efficient database schemas.

## 1. SQLite with Python
Python comes with built-in support for SQLite.

```python
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)')
cursor.execute('INSERT INTO users (name) VALUES (?)', ('Alice',))
conn.commit()
conn.close()
```

## 2. SQLAlchemy (ORM)
An ORM allows you to interact with a database using Python classes instead of raw SQL.

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)

engine = create_engine('sqlite:///app.db')
Base.metadata.create_all(engine)
```

## Exercises
1. Build a simple "Inventory System" that stores products in an SQLite database.
2. Refactor the inventory system to use SQLAlchemy models.
