num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))



ch=input("enter your choice")

if ch == "*":
    print(num1*num2)

elif ch == "-":
    print(num1-num2)

elif ch == "+":
    print(num1+num2)

elif ch == "/":
    if num2 == 0:
        print("cannot devided by zero")

    else:
        print(num1/num2)

else:
    print("invalid choice")