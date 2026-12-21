#  Q.6] Write a program to display data type, memory address and size in bytes of a variable entered by the user.

import sys

x = input("Enter a value: ")

print("Data Type:", type(x))
print("Memory Address:", id(x))
print("Size in Bytes:", sys.getsizeof(x))
