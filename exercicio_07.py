# Write a program which can filter odd numbers in a list by using filter function

def filterOdd(lst):
    return list(filter(lambda num : (num % 2 != 0), lst))

print(filterOdd([0,2,5,8,19,20,34,95]))