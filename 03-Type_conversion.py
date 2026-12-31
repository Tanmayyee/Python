# Implicit Type Conversion------------------------------------------------------------------
a = 10       # int
b = 5.5      # float

c = a + b    # int automatically converted into float

print(c)         # 15.5
print(type(c))   # <class 'float'>


#Explicit Conversion-----------------------------------------------------------------------
a="10"
b=20
c=int(a)+b
print(c)


a = "100"    # string
b = int(a)   # string converted into integer
print(b)         # 100
print(type(b))   # <class 'int'>


# More examples
x = 10
print(float(x))   # 10.0

y = 20
print(str(y))     # "20"

z = 15.8
print(int(z))     # 15 (decimal part removed, round off nhi hota)


# String gets converted into a list of individual characters
a = "hello"
print(list(a))  # ['h', 'e', 'l', 'l', 'o']

#some errors-------------------------------------------------------------------------------------------

# Cannot convert a non-numeric string into an integer
a = "hello"
print(int(a))  # ValueError