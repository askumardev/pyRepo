# 7. Functions

## Concepts

- Definition and calls
- Parameters, arguments, defaults, `*args`, `**kwargs`
- Return values and multiple returns
- Scope and `global`/`nonlocal`
- Recursion
- Lambda, closures, decorators, and generators
- Type hints and docstrings

## Example

```python
def greet(name: str, prefix: str = "Hello") -> str:
    return f"{prefix}, {name}!"

print(greet("Asha"))
```

## Practice

- Reuse validation logic
- Implement recursion
- Build a timer decorator
- Process data with a generator
