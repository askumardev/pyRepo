# Stack class with validation

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]


stack = Stack()
stack.push(10)
stack.push(20)
print("Peek:", stack.peek())
print("Pop:", stack.pop())
print("Empty:", stack.is_empty())

# python3 Basics/data_structures/algorithms/stacks/02_stack_class.py
