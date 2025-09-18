# and
# or
# not
# in
# is

# Arithmetic operators: +, -, *, /, //, %, **

# Comparison operators: ==, !=, >, <, >=, <=

# Assignment operators: =, +=, -=, *=, /=, //=, %=, **=

# Bitwise operators: &, |, ^, ~, <<, >>, >>=, <<=

# Ternary operator: <true_value> if <condition> else <false_value>

# Membership operators: in, not in

# Identity operators: is, is not

# Examples of using some of these operators
from email.mime import message


a = 10
b = 20
c = 30

# Arithmetic operators
sum_ab = a + b
product_bc = b * c

# Comparison operators
is_a_greater = a > b
is_b_equal_c = b == c

# Assignment operators
a += 5  # Equivalent to a = a + 5
b *= 2  # Equivalent to b = b * 2

# Bitwise operators
bitwise_and = a & b
bitwise_or = a | b

# Ternary operator
max_value = a if a > b else b

# Membership operators
is_in_list = a in [1, 2, 3, 10]
is_not_in_list = b not in [1, 2, 3, 10]

# Identity operators
is_a_b = a is b
is_a_not_b = a is not b

print("Sum of a and b:", sum_ab)
print("Product of b and c:", product_bc)
print("Is a greater than b:", is_a_greater)
print("Is b equal to c:", is_b_equal_c)
print("Max value between a and b:", max_value)
print("Is a in list:", is_in_list)
print("Is b not in list:", is_not_in_list)
print("Is a the same as b:", is_a_b)
print("Is a not the same as b:", is_a_not_b)
print("Bitwise AND of a and b:", bitwise_and)
print("Bitwise OR of a and b:", bitwise_or)
print("Updated value of a:", a)
print("Updated value of b:", b)
print("a after += 5:", a)
print("b after *= 2:", b)


high_income = True # If income turn False, it will print "Not eligible for loan" even if good_credit or student is True
good_credit = True
student = True

# Examples 

# if high_income and good_credit:  # We can use ( if high_income and good_credit and not student: ) as well
#  print("Eligible for loan")
# elif high_income or good_credit:
#    print("Maybe eligible for loan")
# elif not student:
#    print("You are not a student, maybe eligible for loan")
# else:
#    print("Not eligible for loan")


# Examples 2

high_income = int(input("Enter your income here:"))
good_credit = int(input("Enter your credit score here:"))
student = input("Are you a student? (yes/no): ").strip().lower()

if student == "no" and good_credit <= (high_income / 2):
    print("Eligible for loan")
elif student == "no" or good_credit >= (high_income / 2):
    print("You have a low credit score and are not eligible for loan")
elif student == "yes" or good_credit <= (high_income / 2):
    print("You are maybe eligible for loan")
elif student == "no" and good_credit >= (high_income / 2):
    print("You are not eligible for loan")