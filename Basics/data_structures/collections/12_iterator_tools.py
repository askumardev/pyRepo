# Iterator and collection utility tools

from itertools import chain, count, cycle, islice, repeat

print("chain:", list(chain([1, 2], [3, 4])))
print("islice:", list(islice(count(10), 5)))
print("repeat:", list(repeat("A", 3)))
print("cycle:", list(islice(cycle(["red", "blue"]), 6)))

# zip, enumerate, map, and filter are also iterator-producing tools.
print("enumerate:", list(enumerate(["a", "b"])))
print("zip:", list(zip([1, 2], ["A", "B"])))
print("map:", list(map(str.upper, ["one", "two"])))
print("filter:", list(filter(lambda value: value % 2 == 0, range(6))))

# python3 Basics/data_structures/collections/12_iterator_tools.py
