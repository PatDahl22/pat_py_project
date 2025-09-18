# Functions in python
# print()   ,  print() used to print output to the console
# input()   ,  input() used to take input from the user
# len()    ,  len() used to get the length (ความยาว) of an object
# type()   ,  type() used to get the type of an object
# str()    ,  str() used to convert an object to a string
# int()    ,  int() used to convert an object to an integer, when you need whole numbers. (จำนวนเต็ม)
# float()  ,  float() used to convert an object to a float (จำนวนเต็ม+จุดทศนิยม)
# bool()   ,  bool() used to convert an object to a boolean
# range()  ,  range() used to create a range object
# abs()    ,  abs() used to get the absolute value of a number, används för att få det absoluta värdet av ett tal
# sum()    ,  sum() used to get the sum of an iterable
# min()    ,  min() used to get the smallest item in an iterable
# max()    ,  max() used to get the largest item in an iterable
# round()  ,  round() used to round a number to a specified number of decimal places, används för att avrunda ett tal till ett visst antal decimaler
# pow()    ,  pow() used to raise a number to a power
# dir()    ,  dir() used to get a list of the attributes and methods of an object, ใช้เพื่อรับรายการคุณลักษณะและวิธีการของวัตถุ
# help()   ,  help() used to get help on a specific object
# enumerate(),  enumerate() used to add a counter to an iterable
# sorted() ,  sorted() used to sort an iterable
# reversed(),  reversed() used to reverse an iterable
# zip()    ,  zip() used to combine two or more iterables
# all()    ,  all() used to check if all elements in an iterable are true
# any()    ,  any() used to check if any element in an iterable is true
# id()     ,  id() used to get the identity of an object
# chr()    ,  chr() used to convert an integer to a character
# ord()    ,  ord() used to convert a character to an integer
# hex()    ,  hex() used to convert an integer to a hexadecimal string
# bin()    ,  bin() used to convert an integer to a binary string
# oct()    ,  oct() used to convert an integer to an octal string
# divmod() ,  divmod() used to get the quotient and remainder of a division
# eval()   ,  eval() used to evaluate a string as Python code
# exec()   ,  exec() used to execute a string of Python code
# format() ,  format() used to format a string
# globals() ,  globals() used to get the global symbol table
# locals()  ,  locals() used to get the local symbol table
# hash()    ,  hash() used to get the hash value of an object
# memoryview(),  memoryview() used to create a memory view object
# callable() ,  callable() used to check if an object is callable
# isinstance(),  isinstance() used to check if an object is an instance of a class
# greetning() ,  greeting() used to greet a user ใช้เพื่อทักทายผู้ใช้

def mf1():  # Define a function named mf1
    print("My funtion 1")
    print("My funtion 2")


mf1()  # Call the function mf1


def mf2(first_name, last_name):  # Define a function named mf2 with parameters first_name and last_name
    # Using f-string to format the output
    print(f"Hello {first_name} {last_name}")
    # Using str.format() to format the output
    print("Hello {} {}".format(first_name, last_name))
    # Using % formatting to format the output
    print("Hello %s %s" % (first_name, last_name))


mf2("Pat", "Dahl")


def mf3(name):
    return f"Hello {name}"  # Return a formatted string


# Call the function mf3 and store the result in the variable result
result = mf3("Pat")
# Call the function mf3 and store the result in the variable greeting
greeting = mf3("Alice")
# reuse  การนำกลับมาใช้ใหม่
# send_email(greeting)
# log(greeting)

mf3("Pat Dahl")  # prints, but you can't capture the value

print(result)  # Print the result
print(greeting)  # Print the greeting


def greet(name):
    return f"Hello {name}"   # good: reusable
    # When to use: reusable functions, testing, web/API code, when the result will be used later (store, modify, send, or print elsewhere).


msg = greet("Pattara")
print(msg)                   # decide to print here


def greet_now(name):
    print(f"Hello {name}")   # side-effect only
    # returns None implicitly, When to use: quick scripts/CLI output, debugging/logging. return f"Hello {name}"


result = greet_now("Patta")    # prints, but result is None


def increment(number, by):
    return number + by


# result = increment(2, 1)  # result is 3
# print(result)
# result is 3  , we can use it directly instead of storing it in a variable first
print(increment(2, 1))


def increment1(number, by=1):  # Default value for 'by' is 1
    return number + by


print(increment1(2))      # Uses default value for 'by', result is 3
print(increment1(2, 2))   # Overrides default value for 'by', result is 4


def multiply(x, y):
    return x*y


print(multiply(2, 3))  # returns 6
print(multiply(y=3, x=4))  # returns 12, keyword arguments
