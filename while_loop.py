number = 10
while number > 0:
    print(number)
    # Equivalent to number = number - 1 (countdown the numbers in the loop by 1)
    number -= 1
print("Countdown the numbers in the loop by 1")

number1 = 20
while number1 > 0:
    print(number1)
    # Equivalent to number1 = number1 // 2 (countdown the numbers in the loop by half)
    number1 //= 2
print("Countdown the numbers in the loop by half.")

number2 = 5
while number2 > 0:
    print(number2)
    if number2 == 3:
        break  # Exit the loop when number2 is 3
    # Equivalent to number2 = number2 - 1 (countdown the numbers in the loop by 1)
    number2 -= 1
print("Exit the loop when number is 3")

number3 = 10
while number3 > 0:
    # Equivalent to number3 = number3 - 1 (countdown the numbers in the loop by 1)
    number3 -= 1
    if number3 % 2 == 0:
        continue  # Skip the rest of the loop for even numbers
    print(number3)  # This will print only odd numbers (9, 7, 5, 3, 1)
print("This will print only odd numbers (9, 7, 5, 3, 1)")

print("Done")


command = ""
while command != "quit":
    command = input("Enter command (type 'quit' to exit): ")
    # Echo the command back to the user
    print("ECHO:", command)
    # Using f-string to display the entered command
    print(f"You entered: {command}")
    # Using str.format() to display the entered command
    print("You entered: {}".format(command))
    # print("You entered: %s" % command)           # Using % formatting to display the entered command
print("Exited the loop. Goodbye!")

# Comparison operators
command1 = ""
while command1.lower() != "quit":  # Convert input to lowercase to handle case-insensitive comparison
    command1 = input("> ")
    # Echo the command back to the user
    print("ECHO:", command1)
    # Using f-string to display the entered command
    print(f"You entered: {command1}")
    # Using str.format() to display the entered command
    print("You entered: {}".format(command1))
    # print("You entered: %s" % command1)           # Using % formatting to display the entered command
print("Exited the loop. Goodbye!")

# Comparison operators
command1 = ""
while command1.lower() != "quit":  # Convert input to lowercase to handle case-insensitive comparison
    command1 = input("> ")
    # Echo the command back to the user
    print("ECHO:", command1)
    # Using f-string to display the entered command
    print(f"You entered: {command1}")
    # Using str.format() to display the entered command
    print("You entered: {}".format(command1))
    # print("You entered: %s" % command1)           # Using % formatting to display the entered command
print("Exited the loop. Goodbye!")

# Comparison operators
command2 = ""
while True:
    command2 = input("> ")
    # Echo the command back to the user
    print("ECHO:", command2)
    # Using str.format() to display the entered command
    print("You entered: {}".format(command2))
    if command2.lower() == "quit":
        # Exit the loop if the command is "quit", so we don't need to check the condition in the while loop
        break
print("Exited the loop. Goodbye!")
