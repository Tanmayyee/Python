#Arithmetic operators--------------------------------------------------------------------------------------------
a=10
b=3

print(a+b)
print(a-b)
print(a*b)


print(a/b) 
#division gives float value

print(a//b)
#floor division gives int value ( small one )
#for example 10//3 gives = 3
#but -10//3 gives = -4 because in -ve  -4 is smaller than -3

print(a**b)
#exponent = 10 to the power of 3

print(a%b)


# Operator Precedence (Highest to Lowest)----------------------------------------------------------------------

# 1. **  → Exponentiation
# 2. *, /, //, %  → Multiplication & Division
# 3. +, -  → Addition & Subtraction

# Without knowing operator precedence, these expressions may look confusing

print(2 + 3 * 4)      # 14, NOT 20 (multiplication first)
print(10 - 2 ** 3)    # 2, NOT 512 (exponentiation first)
print(10 // 2 + 3)    # 8, NOT 1 (division first)


# Use parentheses () to force the order of operations you want

print((2 + 3) * 4)    # 20
print((10 - 2) ** 3)  # 512


# Comparison Operators-----------------------------------------------------------------------------------------
# Comparison operators compare two values and always return a Boolean result (True or False).

# ==  Equal to
print(5 == 5)     # True

# !=  Not equal to
print(5 != 3)     # True

# >   Greater than
print(7 > 3)      # True

# <   Less than
print(2 < 1)      # False

# >=  Greater than or equal to
print(5 >= 5)     # True

# <=  Less than or equal to
print(4 <= 3)     # False


#Logical Operators----------------------------------------------------------------------------------------------

# and - Returns True if both conditions are True
print(5 > 3 and 10 > 5)   # True

# or - Returns True if at least one condition is True
print(5 > 3 or 10 < 5)    # True

# not - Reverses the Boolean result
print(not(5 > 3))         # False