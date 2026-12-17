# match/case value and OR patterns

number = 2

match number:
    case 1:
        print("One")
    case 2 | 3:
        print("Two or three")
    case value if value > 3:
        print("Greater than three:", value)
    case _:
        print("Unknown")

point = (10, 20)
match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print("On x-axis:", x)
    case (0, y):
        print("On y-axis:", y)
    case (x, y):
        print("Point:", x, y)

# python3 Basics/loops/09_match_case_patterns.py
