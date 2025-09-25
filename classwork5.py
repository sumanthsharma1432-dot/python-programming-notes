# TO check whether given number is divisible by 4 & 5465

A = int(input("enter first number"))

if A%4 == 0 and A%5 == 0:
  print("A is dividible with 4 & 5")
elif A%4 == 0:
  print("A is divisible by 4")
elif A%5 == 0:
  print("A is divisible by 5")
else :
  print("A is not divisible by 4 or 5")