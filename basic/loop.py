# loop create repeated actions
for i in range(5):  # Loop from 0 to 4
    print("Hello, World!")


for number in range(1, 6):  # Loop from 1 to 5
    print("My number is", number, number * ".")   # print number and that many dots t.ex. '5 .....'

for number1 in range(1, 10, 2):  # Loop from 1 to 9 with step 2 (odd numbers)
    print("My number is", number1, number1 * ".")   # print number1 and that many dots t.ex. '5 .....'


successful = True
for attempt in range(3):  # Allow up to 3 attempts
    if successful:
        print("Successful")
        break  # Exit the loop if successful


successful = False
for break_attempt in range(3):  # Allow up to 3 attempts
    if successful:
        print("Successful")
        break  # Exit the loop if successful
else:
    print("Attempted 3 times and failed")  # This runs if the loop completes without a break

    
for x in range(10):                           # Loop from 0 to 9
    for y in range(5):                        # Nested loop from 0 to 4
        print(f"({x}, {y})")                  # Print the current pair (x, y)
    if x % 2 == 0:                            # Check if x is even
        continue                              # Skip the rest of the loop for even numbers
    print(x)                                  # This will print only odd numbers (1, 3, 5, 7, 9)    


# Example of using break and continue in a loop
for x in range(10):                           # Loop from 0 to 9
    if x == 5:                                # Check if x is 5
        break                                 # Exit the loop when x is 5
    if x % 2 == 0:                            # Check if x is even
        continue                              # Skip the rest of the loop for even numbers
    print(x)                                  # This will print only odd numbers before 5 (1, 3)

# Examples of string formatting with input
first = input("First name: ")
last = input("Last name: ")
age = input("Age: ")
message = "an adult." if int(age) >= 18 else "a minor."


# Using f-strings (Python 3.6+), Uses f-strings to embed expressions inside string literals, prefixed with 'f'. 
print(f"Hello, my name is {first} {last} and I am {age} years old and I'm {message}")

# Using str.format(), Uses the str.format() method to insert variables into the string at the placeholders {}.
print("Hello, my name is {} {} and I am {} years old and I'm {}".format(first, last, age, message))

# Using % formatting, Uses old printf-style formatting where %s expects strings and %d expects an integer, taking values from the tuple and printing the formatted sentence.
# print("Hello, my name is %s %s and I am %d years old." % (first, last, age))