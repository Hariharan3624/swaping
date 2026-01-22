print("please type in the 3 numbers you want to do your calculation with")
a = int(input("your first number: "))
b = int(input("your second number: "))
c = int(input("your third number: "))
sum = (a*b)+c
print(sum)
variable = (input("if you want to swap your numbers type Y else N: "))
if variable == "Y":
    print("please type in your three swaping numbers: ")
    a = int(input("first number: "))
    b = int(input("second number: "))
    c = int(input("third number: "))
else: 
    print("OK")
sum2 = (a*b)+c
print(sum2)