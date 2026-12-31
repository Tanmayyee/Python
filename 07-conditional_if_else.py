a = int(input("enter a="))
b = int(input("enter b="))

# 4 space or 1 tab space is necessary before print()
if a > b:
    print("a is greater than b")
else:
    print("b is greater than a")


# else if ladder (elif is used instead of else if)-------------------------------------------------------------

age = int(input("enter age"))

if age < 18:
    print("minor")
elif age >= 18 and age <= 60:
    print("eligible")
else:
    print("old")


#nested---------------------------------------------------------------------------------------------------------

age=int(input("enter age ="))
has_id=input("enter yes/no: ").lower()

if age>=18:
    print("eligible age")
    if has_id=="yes":
        print("ID OK !!!")
    elif has_id=="no":
        print("ID not Ok!!!")
    else:
        print("invalid id input")
else:
    print("not eligible")


#Ternary Operator (Short-hand if-else)--------------------------------------------------------------------------
person_age=int(input("enter age of person= "))

print("adult") if person_age>=18 else print("minor")

#with variable =
status="adult" if person_age>=18 else "minor"
print(status)