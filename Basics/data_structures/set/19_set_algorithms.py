# Common set algorithms

python_students = {"Asha", "Ravi", "Neha", "Sam"}
java_students = {"Ravi", "Kiran", "Sam", "Ali"}

print("Both classes:", python_students & java_students)
print("Python only:", python_students - java_students)
print("Java only:", java_students - python_students)
print("Either class:", python_students | java_students)

print("Any common student:", bool(python_students & java_students))
print("No overlap:", python_students.isdisjoint({"Leo", "Mia"}))

# python3 Basics/data_structures/set/19_set_algorithms.py
