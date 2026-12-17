# python3 Basics/data_structures/arr/12_array_append_input.py

from array import *

arr = array('i',[])
n = int(input("Enter length:: "))

for i in range(n):
  x = int(input("Enter next value:: "))
  arr.append(x)

print(arr)
