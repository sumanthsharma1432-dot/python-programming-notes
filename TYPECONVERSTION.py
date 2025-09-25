# LIST -----  TUPLE 

my_list = [10, 20, 30, 40, 50]

my_tuple = tuple(my_list)

print( my_list)
print(type(my_tuple))

# TUPLE ----- LIST 

my_tuple = (10, 20, 30, 40, 50)

my_list  = list(my_tuple)

print( my_tuple)
print(type(my_list))

# LIST ---- SET

my_list = [10, 20, 30, 40, 50]

my_set = set(my_list) 

print( my_set)
print(type(my_set))

# SET ---- LIST

my_set = {10, 20, 30, 40, 50}

my_list = list(my_set)

print( my_list)
print(type(my_list))

# dictionary to list of keys

my_dict = {"a": 1, "b": 2, "c": 3}

keys_list = list(my_dict.keys())

print(keys_list)

# Convert dictionary values to a list

my_dict = {"a": 10, "b": 20, "c": 30, "d": 40}

values_list = list(my_dict.values())

print("List of values:", values_list)

# Convert dictionary to list of items

my_dict = {"a": 1, "b": 2, "c": 3}

items_list = list(my_dict.items())
 
print(items_list)


# ARRAY

import array 
num = array.array('i',[1,2,3,4,5])
print(num)