# keyword arguments
def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")

introduce(age=29, name="hero")

# positional arguments
def add(a, b):
    print("Sum is:", a + b)

add(5, 10)

# default arguments
def greet(name="guest"):
    print("Hello,", name)

greet()       
greet("ram")  

  def mul_numbers(a, b):
    result = 0
   # add 'a' exactly 'b' times
    for _ in range(b):
        result += a

    # if result should be negative
    if negative:
        result = -result

    return result
