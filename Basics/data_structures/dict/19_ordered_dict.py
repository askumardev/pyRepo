# OrderedDict: explicit insertion-ordered dictionary behavior

from collections import OrderedDict

ordered = OrderedDict()
ordered["first"] = 1
ordered["second"] = 2
ordered["third"] = 3

print("OrderedDict:", ordered)
ordered.move_to_end("first")
print("First moved to end:", ordered)
ordered.move_to_end("third", last=False)
print("Third moved to start:", ordered)

print("Pop last:", ordered.popitem(last=True))

# Modern dict preserves insertion order, but OrderedDict adds move/pop controls.

# python3 Basics/data_structures/dict/19_ordered_dict.py
