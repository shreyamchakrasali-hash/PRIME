# Check if a number is even or odd

# Input from the user
num = int(input("Enter a number: "))

# Check condition
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")
# Program to check whether a number is prime or not

num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a prime number.")
else:
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(num, "is a prime number.")
    else:
        print(num, "is not a prime number.")
