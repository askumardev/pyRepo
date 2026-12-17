# 12. Functional and Advanced Language Features

## Concepts

- Pure functions and comprehensions
- `map()`, `filter()`, `reduce()`
- Closures and partial functions
- Memoization
- Context managers
- Generators and iterators
- Decorators and descriptors
- Metaclasses
- Type hints and scope traps

## Example

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(number):
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)
```

## Practice

- Build reusable decorators
- Implement an LRU cache
- Convert callbacks into pipelines
