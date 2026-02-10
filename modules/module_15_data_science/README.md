# Module 15: Data Science Foundations

## Objectives
- Efficient numerical computing with **NumPy**.
- Data manipulation with **Pandas**.
- Basic automation and data visualization.

## 1. NumPy
NumPy provides powerful N-dimensional arrays for fast mathematical operations.

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr * 2) # Vectorized operation: [2, 4, 6, 8, 10]
```

## 2. Pandas
Pandas is the core library for data analysis, providing the `DataFrame` object.

```python
import pandas as pd

df = pd.read_csv('data.csv')
print(df.describe()) # Statistical summary
print(df[df['age'] > 30]) # Filtering
```

## Exercises
1. Load a CSV dataset and calculate the average, median, and standard deviation of a numeric column.
2. Create a script that automates the cleaning of a messy Excel/CSV file (removing nulls, fixing types).
