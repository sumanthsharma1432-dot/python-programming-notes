

num = 100

while num <= 500:
    # Start by assuming the number is prime
    is_prime = True
    
    # Only check numbers greater than 1
    if num > 1:
        # Check if num can be divided by any number from 2 to num-1
        i = 2
        while i < num:
            if num % i == 0:
                is_prime = False  # num is not prime
                break
            i += 1
        
        # If num is prime, print it
        if is_prime:
            print(num)
    
    num += 1