# OrderedDict: move, pop, and reverse operations

from collections import OrderedDict

ordered = OrderedDict([("first", 1), ("second", 2), ("third", 3)])
print("OrderedDict:", ordered)

ordered.move_to_end("first")
print("Moved first to end:", ordered)
ordered.move_to_end("third", last=False)
print("Moved third to start:", ordered)
print("Reverse:", OrderedDict(reversed(list(ordered.items()))))

# python3 Basics/data_structures/collections/09_ordered_dict.py
