# 10. Object-Oriented Programming

## Concepts

- Classes and objects
- Constructors and methods
- Instance, class, and static methods
- Encapsulation and properties
- Inheritance and multiple inheritance
- Method overriding and polymorphism
- Duck typing and abstract classes
- Composition, dataclasses, magic methods
- SOLID principles

## Example

```python
class Account:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        self.balance += amount
```

## Practice

- Bank account model
- Library or e-commerce system
- Inheritance hierarchy
