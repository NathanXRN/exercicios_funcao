# Two different numbers are called amicable numbers if the sum of the proper divisors of each is equal to the other number. 
# For example 220 and 284 are amicable numbers.

def sumPdivisors(num):
    divisors_sum = 1 if num > 1 else 0
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            divisors_sum += i 
    return divisors_sum

def amicablePair(num1, num2):
    return (sumPdivisors(num1) == num2) and (sumPdivisors(num2) == num1)

def amicableNum(lower, upper):
    for num in range(lower, upper + 1):
        for num_ in range(num + 1, upper + 1):
            if amicablePair(num, num_):
                print(num, num_)

amicableNum(1, 1000)