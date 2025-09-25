

A = int(input("enter first number"))

if A <= 1:
    print(f"{A} is a not a prime number")

if A > 1:
  for i in range(2, A+1):
    if A % i == 0 :
        print(A,"is not a prime number")
        pass

    else: 
        print(A,"is not a prime number")
else:
    print(f"{A} is a prime number")