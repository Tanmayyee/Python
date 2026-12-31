name = "tanmay"
age = 20

# Basic print statement: Displays multiple values separated by spaces
print("My name is", name, "and my age is", age)

# f-strings: Used to insert variables and expressions directly inside a string
print(f"My name is {name} and I am {age + 2} years old")


# end: By default, print() moves to a new line after printing.
# Using end changes what is printed at the end (default is "\n").
print(name, end='_')
print(age)


# sep: By default, print() separates multiple values with a space.
# Using sep changes the separator between the values.
print(name,age, sep=" $ ")