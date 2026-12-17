# Instance methods

# Explanation:
# Instance methods receive self and can access or modify instance state.

class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1


counter = Counter()
counter.increment()
counter.increment()
print("Value:", counter.value)

# python3 Basics/oops/06_instance_methods.py
