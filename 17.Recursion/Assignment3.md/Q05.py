"""Find the Product of Digits"""

product = 1
def digits_product(number):
    global product
    number = str(number)
    if number == "":
        return
    product *= int(number[0])
    digits_product(number[1:])
    return product

print(digits_product(234))
