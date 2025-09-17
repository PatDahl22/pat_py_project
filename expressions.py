# Boolean expressions
# 10 > 3 # Greater than
# 10 >= 3 # Greater than or equal to
# 10 < 3 # Less than
# 10 <= 3 # Less than or equal to
# 10 == 3 # Equal to
# 10 != 3 # Not equal to

# Examples of boolean expressions
print(10 > 3)      # True
print(10 >= 3)     # True
print(10 < 3)      # False
print(10 <= 3)     # False
print(10 == 3)     # False
print(10 != 3)     # True

# Examples of boolean expressions with variables
x = 10
y = 3
print(x > y)       # True
print(x >= y)      # True
print(x < y)       # False
print(x <= y)      # False
print(x == y)      # False
print(x != y)      # True
print(x + 7 > y)   # True
print(x - 7 < y)   # False
print(x * 2 == y)  # False
print(x / 2 != y)  # True


# Examples of boolean expressions with strings
fruit = "Apple"              # Assigns the string "Apple" to the variable fruit.
print(fruit == "Apple")      # Prints True because fruit exactly equals "Apple".
print(fruit != "Banana")     # Prints True because fruit is not equal to "Banana".
print(fruit == "apple")      # Prints False because string comparison is case-sensitive.
print("A" in fruit)          # Prints True because "A" is a substring of fruit.
print("a" in fruit)          # Prints False because "a" is not a substring of fruit (case-sensitive).
print("pp" in fruit)         # Prints True because "pp" is a substring of fruit.
print("z" in fruit)          # Prints False because "z" is not a substring of fruit.
print("App" in fruit)       # Prints True because "App" is a substring of fruit.


# Examples of boolean expressions with multiple strings
fruit2 = "Banana"
print(fruit == "Apple" and fruit2 == "Banana")  # Prints True because fruit is "Apple" and fruit2 is "Banana".
print(fruit == "Apple" or fruit2 == "Banana")   # Prints True because fruit is "Apple" or fruit2 is "Banana".
print(not (fruit == "Apple"))                     # Prints False because fruit is "Apple".
print(not (fruit2 == "Banana"))                   # Prints False because fruit2 is "Banana".
print(fruit == "Apple" and fruit2 == "Orange")   # Prints False because fruit2 is not "Orange".
print(fruit2 == "Apple" or fruit == "Banana")    # Prints False because neither fruit2 is "Apple" nor fruit is "Banana".
print(fruit == "Apple" or fruit2 == "Orange")    # Prints True because fruit is "Apple". 

# Examples of boolean expressions with numbers
num1 = 10
num2 = 5
print(num1 > 5 and num2 < 10)    # Prints True because num1 is greater than 5 and num2 is less than 10.
print(num1 > 5 or num2 > 10)     # Prints True because num1 is greater than 5.
print(not (num1 < 5))             # Prints True because num1 is not less than 5.
print(not (num2 > 10))            # Prints True because num2 is not greater than 10.
print(num1 == 10 and num2 == 5)   # Prints True because num1 is 10 and num2 is 5.
print(num1 == 10 or num2 == 10)    # Prints True because num1 is 10.
print(num1 != 10 and num2 != 5)   # Prints False because num1 is 10 and num2 is 5.
print(num1 != 10 or num2 != 5)    # Prints False because num1 is 10 and num2 is 5.
print((num1 > 5 and num2 < 10) or (num1 < 5 and num2 > 10))  # Prints True because the first part is True.
print((num1 > 5 and num2 > 10) or (num1 < 5 and num2 < 10))  # Prints False because both parts are False.


# Note: ==, !=, and the in substring check are case-sensitive unless you normalize (e.g., compare fruit.lower()).