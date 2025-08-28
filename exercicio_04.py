# Write a funtion that converts a decimal number to binary number.

def decimal_to_binary(num):

    if num == 0:
        return "0"
    elif num == 1:
        return "1"
    return decimal_to_binary(num // 2) + str(num % 2)

print(decimal_to_binary(11))


