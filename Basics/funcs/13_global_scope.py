# global statement

counter = 0


def increment():
    global counter
    counter += 1


increment()
increment()
print("Counter:", counter)

# python3 Basics/funcs/13_global_scope.py
