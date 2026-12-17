# map() and filter()

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda number: number ** 2, numbers))
even = list(filter(lambda number: number % 2 == 0, numbers))

print("Squares:", squares)
print("Even:", even)

# python3 Basics/funcs/18_map_filter.py
