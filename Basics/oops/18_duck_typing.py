# Duck typing

# Explanation:
# Python cares about available behavior, not exact inheritance.
# "If it walks like a duck and speaks like a duck, it can be used as a duck."

class Document:
    def execute(self):
        return "Opening document"


class Image:
    def execute(self):
        return "Showing image"


def run(item):
    print(item.execute())


run(Document())
run(Image())

# python3 Basics/oops/18_duck_typing.py
