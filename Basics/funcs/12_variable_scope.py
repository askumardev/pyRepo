# Local and global variable scope

name = "Global"


def show_name():
    name = "Local"
    print("Inside:", name)


show_name()
print("Outside:", name)

# python3 Basics/funcs/12_variable_scope.py
