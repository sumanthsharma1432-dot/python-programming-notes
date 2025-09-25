# ARRAY

import array 
num = array.array('i',[1,2,3,4,5])
print(num)

# inserting nums 

num.insert(1,10)
print(num)

# delete of numbers

num.remove(1)
print(num)

del num[4]
print(num)

# basic operations on array

print(len(num))
print(sum(num))
print(max(num))
print(min(num))