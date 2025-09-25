cars = ('lamborghini' , 'bugati' , 'RR' , 'BMW' , 'ferrari' , 'toyota')
print(cars[:3])
print(cars[1:6:3])
print(cars[2:])
print(cars[::4])
print(cars[:-2])

# count method
num = (1,2,3,2,1,4,4,6,3,5,9,6,7,3)
count_2 = num.count(2)
count_3 = num.count(3)
count_4 = num.count(4)
count_5 = num.count(5)
count_6 = num.count(6)
print(count_2)
print(count_3)
print(count_4)
print(count_5)
print(count_6)

# INDEX METHOD
cars = ('lamborghini' , 'bugati' , 'RR' , 'BMW' , 'ferrari' , 'toyota')
index_lamborghini=cars.index('lamborghini')
index_bugati=cars.index('bugati')
index_RR=cars.index('RR')
index_BMW=cars.index('BMW')
index_ferrari=cars.index('ferrari')
index_toyota=cars.index('toyota')
print(index_BMW)
print(index_bugati)
print(index_ferrari)
print(index_lamborghini)
print(index_RR)
print(index_toyota)

# break the loop
for num in  range(1,10):
    if num == 5:
        print("breaking the loop at num 5")
        break
    print("Number:" , num)

num = {1, 3, 6, 5, 8, 7}

for A in num:
    if A % 2 == 0:
        print("First even number found:", A)
        break
    print(A)   # prints numbers until first even is found
else:
    print("No even number found")


# pass system
for i in range(1, 6):
    if i == 0:
        pass   # does nothing, just a placeholder
    print(i)
 

 # sets data types
 A ={ 3 , 5 , 4 , 8 , 1 , 56 , 3 , 5 , 9 , 2  , 4 , 4 , 1 , 5 , 6 , 8 , 6 , 7 , 9 ,  0 , 2 }
print(A)
