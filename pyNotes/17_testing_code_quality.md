# 17. Testing and Code Quality

## Concepts

- Unit, integration, and end-to-end tests
- `pytest` and `unittest`
- Fixtures and mocks
- Test-driven development
- Coverage
- PEP 8, linting, formatting, and type checking
- CI/CD, logging, and docstrings

## Example

```python
# test_math_utils.py

def add(left, right):
    return left + right


def test_add():
    assert add(2, 3) == 5
```

## Practice

- Test success and error paths
- Use fixtures
- Generate coverage reports
