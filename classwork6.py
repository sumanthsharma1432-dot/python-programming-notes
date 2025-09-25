#programme for user weight and category

A = float(input("user weight"))
B = float(input("user height"))
BMI = A/B

print("your BMI is", BMI)


if BMI < 50: 
    print("user is underweight")
elif BMI < 80 and BMI >= 50:
    print("user is below weight")
else: 
    print("user is over weight")