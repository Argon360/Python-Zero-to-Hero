# Exercise 1: Data Analysis with Pandas
import pandas as pd
import numpy as np

# Create fake data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, np.nan, 22],
    'Salary': [50000, 60000, 70000, 45000, 52000]
}

df = pd.DataFrame(data)

def analyze_data(df):
    # TODO: 
    # 1. Fill missing Age with the mean age
    # 2. Calculate average salary
    # 3. Return the name of the person with the highest salary
    pass

print(analyze_data(df))
