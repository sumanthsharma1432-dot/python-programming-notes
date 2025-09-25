
# CONTINUE STATEMENT

for num in range(1,6):
   if num == 3:
    print("skipping number 3")
    continue
   print("number:" , num)

# skip negative numbers

numbers = [3 , -5 , 4 , -8 , 1 , -56 , -3 , 5 , -9 ,]

for A in numbers:
    if A < 0:
        print("Skipping negative number:", A)
        continue
    print("Number:", A)

# skip multiple of 3:

for num in range(1,20):
   if num % 3 == 0:
      print("skipping multiple of 3")
      continue
   print("number:" , num)

   # pass  statement
   
   for num in range(1,6):
      if num == 3:
         pass
      print("numbers:" , num)


# Program to check whether a number is even or odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is Even")
    pass
else:
    print(f"{num} is Odd")