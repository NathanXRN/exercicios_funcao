# A number is called perfect if the sum of proper divisors of that number is equal to the number. 
# For example 28 is perfect number, since 1+2+4+7+14=28. 
# Write a program to print all the perfect numbers in a given range

def isPerfect(num):
    if num < 2:
        return False 
    divisors_sum = 1

    for i in range(2, num // 2 + 1):
        if num % i == 0:
            divisors_sum += i
    return divisors_sum == num

def perfectNums(lower, upper):

    for i in range(lower, upper + 1):
        if isPerfect(i):
            print(i)

perfectNums(0, 100)