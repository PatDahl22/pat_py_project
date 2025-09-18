age = 20
# Ternary operator to check if age is 18 or older
is_adult = True if age >= 18 else False
print(f"Is adult: {is_adult}")
# Output: Is adult: True

age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")


# Using ternary operator to achieve the same result
age = int(input("Enter your age: "))
if age >= 18:
    message = "You are an adult."
elif age >= 13:
    message = "You are a teenager."
else:
    message = "You are a child"
print(message)


# Nested ternary operator
age = int(input("Enter your age: "))
message = "You are an adult." if age >= 18 else "You are a teenager." if age >= 13 else "You are a child."
print(message)

# Note: While nested ternary operators can be used, they can reduce code readability. Use them judiciously.