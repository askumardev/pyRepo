# Positional, keyword, and mixed arguments


def student_record(student_id, name, course):
    print(student_id, name, course)


student_record(101, "Asha", "Python")
student_record(102, name="Ravi", course="Java")
student_record(student_id=103, name="Neha", course="C++")

# python3 Basics/funcs/04_positional_keyword_arguments.py
