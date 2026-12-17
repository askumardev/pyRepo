# 11. Exception Handling and Debugging

## Concepts

- `try`, `except`, `else`, `finally`
- Built-in exceptions
- Custom exceptions and `raise`
- Exception chaining
- Assertions
- Logging and stack traces
- Breakpoints and defensive programming

## Example

```python
try:
    value = int(input("Number: "))
except ValueError:
    print("Please enter an integer")
else:
    print(value)
finally:
    print("Finished")
```

## Practice

- Handle invalid input
- Create domain-specific exceptions
- Log errors
