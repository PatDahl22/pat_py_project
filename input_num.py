import math

# input function always returns a string
# we need to convert it to int or float if we want to do math operations

# float(x) converts string x to a floating-point number
# int(x) converts string x to an integer
# bool(x) converts string x to a boolean value (True or False)
# str(x) converts x to a string

x = input("x: ")
print(type(x))

y = int(x) + 5
print(f"x is {x}, y = ({x}) + 5 = {y}")   # Converts string x to an integer and adds 5


z = float(x) + 0.5                        # Converts string x to a floating-point number and adds 0.5
print(f"x is {x}, z = {x} + 0.5 = {z}") # Converts string x to a float and adds 0.5

a = input("a: ")
b = input("b: ")
c = int(a) + int(b)                       # Converts strings a and b to integers and adds them
print(f"a is {a}, b is {b}, c = {a} + {b} = {c}")   # Converts strings a and b to integers and adds them


print(bool("False"))  # Non-empty string, so it's True
print(bool(""))       # Empty string, so it's False
print(bool(0))        # Zero, so it's False
print(bool(1))        # Non-zero integer, so it's True

print(str(123))       # Converts integer 123 to string "123"
print(str(45.67))     # Converts float 45.67 to string "45.67"
print(str(True))      # Converts boolean True to string "True"

