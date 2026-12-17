# Static methods

# Explanation:
# @staticmethod methods do not receive self or cls. They are utility functions in a class namespace.

class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32


print(Temperature.celsius_to_fahrenheit(30))

# python3 Basics/oops/08_static_methods.py
