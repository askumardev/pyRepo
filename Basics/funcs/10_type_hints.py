# Function type hints


def add(first: int, second: int) -> int:
    return first + second


def greeting(name: str) -> str:
    return f"Hello, {name}"


def is_adult(age: int) -> bool:
    return age >= 18


print(add(10, 20))
print(greeting("Asha"))
print(is_adult(22))

# python3 Basics/funcs/10_type_hints.py
