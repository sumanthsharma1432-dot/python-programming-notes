#### write a function largest of three (a,b,c)
n1 = int(input("enter first number"))
n2 = int(input("enter second number"))
n3 = int(input("enter third number"))

def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))

### reverse string
str= input("enter string")

def reverse_string(s):
    return s[::-1]
print(reverse_string(str))

####
word=input('enter your name ')
def count_vowel(word):
    vowels = "aeiouAEIOU"
    count = 0
for char in word:
    if char in vowels:
        count += 1
        
    return count

print(count_vowels(word))