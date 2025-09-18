# type funtion   interables is a funtion that return the type of an object, รายการที่ทำซ้ำได้

print(type(123))        # <class 'int'>
print(type(45.67))      # <class 'float'>
print(type("Hello"))    # <class 'str'>
print(type(True))       # <class 'bool'>
print(type([]))         # <class 'list'>
print(type(()))         # <class 'tuple'>
print(type({}))         # <class 'dict'>

print(type(range(5)))   # <class 'range'>
print(type(5 > 3))      # <class 'bool'>
print(type(5.0))        # <class 'float'>
print(type(5))          # <class 'int'>
print(type(5 + 3))      # <class 'int'>
print(type(5 / 2))      # <class 'float'>
print(type(5 // 2))     # <class 'int'>
print(type(5 * 2))      # <class 'int'>
print(type(5 ** 2))     # <class 'int'>
print(type(5 % 2))      # <class 'int'>
print(type(5 - 2))      # <class 'int'>
print(type(5 + 2.0))    # <class 'float'>
print(type(5 * 2.0))    # <class 'float'>
print(type(5 / 2.0))    # <class 'float'>
print(type(5 // 2.0))   # <class 'float'>
print(type(5 ** 2.0))   # <class 'float'>
print(type(5 % 2.0))    # <class 'float'>


# Iterables การวนซ้ำ
for item in "Python":    # Iterates over each character in the string "Python"
    print(item)
for item in [1, 2, 3]:   # Iterates over each item in the list [1, 2, 3]
    print(item)
for item in (1, 2, 3):   # Iterates over each item in the tuple (1, 2, 3)
    print(item)

shopping_cart = ["apple", "banana", "cherry"]
for item1 in shopping_cart:  # Iterates over each item in the shopping_cart list
    print(item1)             # Prints each item in the shopping_cart list
    print(len(item1))        # Prints the length of each item in the shopping_cart list
print("Done")              # Prints "Done" after the loop completes