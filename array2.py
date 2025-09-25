# work no 1
import array

num = array.array('i', [10, 20, 30, 40, 50])

print("First element:", num[0])

print("Last element:", num[-1])

# work no 2
print(num[2:6])

# work no 3 

print(num[-3:])

# work no 4
print(num[::2])

# work no 6
print(num[::-1])


# work no 5

array = [5, 10, 15, 20, 25, 30]

first_four = array[:4]

result = sum(first_four)

print("First four elements:", first_four)
print("Sum:", result)
