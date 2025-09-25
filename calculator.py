# Very Simple Calculator

A = int(input("Enter first number: "))
B = int(input("Enter second number: "))
C = input("Enter operator (+, -, *, /): ")

if C == "+":
    print("Result =", a + b)
elif C == "-":
    print("Result =", a - b)
elif C == "*":
    print("Result =", a * b)
elif C == "/":
    if b != 0:
        print("Result =", a / b)
    else:
        print("Error: Cannot divide by zero")
else:
    print("Invalid operator")
