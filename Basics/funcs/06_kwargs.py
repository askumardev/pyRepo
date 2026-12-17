# **kwargs: variable keyword arguments


def student_details(**details):
    for key, value in details.items():
        print(key, "=", value)


student_details(name="Asha", age=22, course="Python")

values = {"name": "Ravi", "age": 24}
student_details(**values)

# python3 Basics/funcs/06_kwargs.py
