# Module 12: Concurrency & Parallelism

## Objectives
- Understand the **Global Interpreter Lock (GIL)**.
- Use **Multiprocessing** for CPU-bound tasks.
- Master **Asyncio** for I/O-bound tasks.

## 1. Threading vs. Multiprocessing
- **Threading**: Good for I/O (waiting for networks/files). Limited by the GIL.
- **Multiprocessing**: Good for CPU-heavy math/processing. Runs on multiple cores.

```python
from multiprocessing import Process

def heavy_math(n):
    return n * n

if __name__ == "__main__":
    p = Process(target=heavy_math, args=(10,))
    p.start()
    p.join()
```

## 2. Asyncio (Asynchronous I/O)
Allows a single thread to handle thousands of concurrent connections.

```python
import asyncio

async def fetch_data():
    print("Start fetching...")
    await asyncio.sleep(2) # Simulate network delay
    print("Done fetching!")
    return {"data": 123}

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

## Exercises
1. Write a script that downloads 10 images concurrently using `asyncio` and `httpx`.
2. Compare the execution time of a CPU-intensive calculation using a single thread vs. multiple processes.
