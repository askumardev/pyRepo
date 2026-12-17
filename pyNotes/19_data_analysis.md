# 19. Data Analysis

## NumPy

- Arrays and shapes
- Indexing, slicing, broadcasting
- Aggregation and linear algebra

## Pandas

- Series and DataFrames
- CSV and Excel input
- Filtering and sorting
- `groupby`, merge, and join
- Missing data and data cleaning

## Example

```python
import pandas as pd

frame = pd.read_csv("sales.csv")
print(frame.groupby("category")[["sales"]].sum())
```

## Practice

- Analyze a CSV dataset
- Clean missing values
- Build grouped summaries
