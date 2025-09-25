# Home work NO = 3

A = int(input("enter first number"))

if A%3 == 0 and A%5 == 0:
  print("A is dividible with 3 & 5")
elif A%3 == 0:
  print("A is divisible by 3")
elif A%5 == 0:
  print("A is divisible by 5")
else :
  print("A is not divisible by 3 or 5")