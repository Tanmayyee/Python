#While Loop---------------------------------------------------------------------------------------------------
i=1
while i<=10:
    print(i,end=" ")
    i+=1

# python does not support i++ or i--

#For Loop-----------------------------------------------------------------------------------------------------

# Python does not support the (for(int i; i<=5; i+=2)) syntax.
# Instead, Python uses the range() function to define start, stop, and step.

#ex-
for i in range(1,11):
    print(i,end=' ')

#ex-
for i in range(1,11,2):
    print(i,end=' ')

# ex- negative for loop
for i in range(10,0,-1):
    print(i,end=' ')

# #ex- 
start=int(input("enter start = "))
end=int(input("enter end = "))

for i in range(start,end+1):
    print(i,end=" ")
    