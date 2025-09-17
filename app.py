

print("Hello, World!")
print("*" * 10)

students_count = 1000
rating = 4.99
is_published = True
course_name = "Python Programming"


print(students_count)
print(rating)
print(is_published)
print(course_name)


course = "Python Programming"
print(len(course))
print(course[0])
print(course[-1])
print(course[0:3])
print(course[1:])
print(course[:3])
print(course[:])
print(course.upper())
print(course.lower())
print(course.find("Pro"))
print(course.replace("P", "J"))
print("Python" in course)


# \"  Escapes a double quote so it can appear inside a double-quoted string.
# \'  Escapes a single quote so it can appear inside a single-quoted string.
# \\  Inserts a single backslash character.
# \n  Newline (line feed, U+000A): moves to the start of the next line.
# \t  Horizontal tab (U+0009): moves to the next tab stop.
# \r  Carriage return (U+000D): returns the cursor to the start of the current line.
# \b  Backspace (U+0008): moves the cursor one position back (often erasing the previous char in terminals).
# \f  Form feed (U+000C): page break; rarely used today.
# \v  Vertical tab (U+000B): moves down to the next vertical tab stop; rarely used.
# \a  Bell/alert (U+0007): may cause the system to emit
# \ooo  Character with octal value ooo (1 to 3 digits).
# \xhh  Character with hex value hh (exactly two hex digits, 00–FF).
# \uxxxx  Unicode character with code point U+xxxx (exactly four hex digits).
# \Uxxxxxxxx  Unicode character with code point U+xxxxxxxx (eight hex digits, up to U+10FFFF).

course = "Python \'Programming"
print(course)


# full = first + " " + last                 — Concatenates the two strings with a literal space in between.
# full = f"{first} {last}"                  — Uses an f-string (formatted string literal) to embed the variables directly.
# full = "%s %s" % (first, last)            — Uses the old-style string formatting with the % operator.
# full = "{} {}".format(first, last)        — Uses the str.format() method with positional arguments.
# full = "{1} {0}".format(first, last)      — Uses the str.format() method with indexed placeholders.
# full = "{f} {l}".format(f=first, l=last)  — Uses the str.format() method with named placeholders.

first = "Pat"
last = "Dahl"
full1 = first + " " + last
full2 = f"{first} {last}"
full3 = "%s %s" % (first, last)
full4 = "{} {}".format(first, last)
full5 = "{1} {0}".format(first, last)
full6 = "{f} {l}".format(f=first, l=last)
full7 = f"{len(first)} {last}"
full8 = f"First name is {len(first)} characters long"
full9 = f"First name is {len(first)} characters long \nand last name is {len(last)} characters long"  # Centered within 10 spaces
full10 = f"Total length is {len(first) + len(last)} characters long"

print(full1)
print(full2)
print(full3)
print(full4)
print(full5)
print(full6)
print(full7)
print(full8)
print(full9)
print(full10)



course = "Python Programming"

print(course)                           # Original string
print(len(course))                      # Length of the string
print(course.upper())                   # Prints an all-uppercase version of course.
print(course.lower())                   # Prints an all-lowercase version of course.
print(course.title())                   # Prints the title-cased version of course.
print(course.strip())                   # Removes whitespace from the beginning and end.
print(course.find("P"))                 # Finds the first occurrence of "P".
print(course.find("Pro"))               # Finds the first occurrence of "Pro".
print(course.replace("P", "J"))         # Replaces all occurrences of "P" with "J".
print("Python" in course)               # Prints True if the substring "Python" appears in course; otherwise False.
print("JROGRAMMING" in course)          # Prints True only if that exact uppercase substring appears in course; otherwise False.


x = 10
y = 3
print("Addition:", x + y)       # Addition
print("Subtraction:", x - y)    # Subtraction
print("Multiplication:", x * y) # Multiplication
print("Division:", x / y)       # Division (results in a float)
print("Floor Division:", x // y)      # Floor Division (results in an integer)
print("Modulus:", x % y)       # Modulus (remainder)
print("Exponentiation:", x ** y)      # Exponentiation (x raised to the power of y)

print("Rounded Division:", round(x / y, 2))  # Rounds the result of x / y to 2 decimal places
print("Absolute Value:", abs(-x))          # Absolute value of -x
print("Power:", pow(x, y))        # x raised to the power of y
print(max(x, y))        # Maximum of x and y
print(min(x, y))        # Minimum of x and y

import math

print(math.ceil(2.3))    # Rounds 2.3 up to the nearest integer (3)
print(math.floor(2.7))   # Rounds 2.7 down to the nearest integer (2)
print(math.sqrt(16))     # Square root of 16 (4.0)
print(math.factorial(5)) # Factorial of 5 (120)
print(math.gcd(48, 18))  # Greatest common divisor of 48 and 18 (6)
print(math.pi)           # Value of π (3.141592653589793)
print(math.e)            # Value of e (2.718281828459045)
print(math.log(100, 10)) # Logarithm base 10 of 100 (2.0)
print(math.sin(math.pi / 2))  # Sine of π/2 radians (1.0)
print(math.cos(0))           # Cosine of 0 radians (1.0)

