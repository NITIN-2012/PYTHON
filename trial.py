n =int(input("enter the number"))
b = 1
for i in range(1, n+1):
    b = b * i
print("The factorial is : ", end="")
print(b)