# Write a program to print twin primes less than 1000. If two consecutive odd numbers are both prime then they are known as twin primes.

def checkPrime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def twinPrime(max_num):
    for first_num in range(3, max_num, 2):
        second_num = first_num + 2
        if checkPrime(first_num) and checkPrime(second_num):
            print(f"{first_num} and {second_num}")

print("Twin Prime: ")

twinPrime(1000)