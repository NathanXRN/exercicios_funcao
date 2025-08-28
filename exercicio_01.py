# Write a function that inputs a number and prints the multiplication table of that number.

def multiplication_table(num):

    for i in range(1, 11):
        mult = num * i
        print(f" {num} * {i} = {mult} ")
    return mult
    
multiplication_table(9)

