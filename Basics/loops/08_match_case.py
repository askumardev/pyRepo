# match/case structural pattern matching

command = "start"

match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case "pause":
        print("Paused")
    case _:
        print("Unknown command")

# python3 Basics/loops/08_match_case.py
