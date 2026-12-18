num = 5
print(id(5))   #10914624
print(id(num)) #10914624
name = "satish"
print(id(name)) #140473982407208(this value changes every time it executes)
b = num
print(id(b)) #10914624

PI = 3.14
print(PI)

# python3 Basics/var/var_address.py

# The id() function returns a unique id for the specified object.
# All objects in Python has its own unique id.
# The id is assigned to the object when it is created.
# The id is the object's memory address, and will be different for each time you run the program.