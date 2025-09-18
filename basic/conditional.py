temperature = 30
if temperature > 25:
    print("It's a hot day")
    print("Drink plenty of water")
elif temperature > 15:               # temperature is between 16 and 25
    print("It's a nice day")
    print("Enjoy the weather")

else:                               # temperature is 15 or less
    print("It's a cold day")
    print("Wear warm clothes")

print("Enjoy your day")
# Output depends on the value of temperature variable


# More interactive version with user input

# User inputs the temperature value
temperature = int(input("Temperature is: "))
if temperature > 25:
    print("It's a hot day")
    print("Drink plenty of water")
elif temperature > 15:               # temperature is between 16 and 25
    print("It's a nice day")
    print("Enjoy the weather")
else:                               # temperature is 15 or less
    print("It's a cold day")
    print("Wear warm clothes")

print("Enjoy your day")
# Output depends on the value of temperature variable
