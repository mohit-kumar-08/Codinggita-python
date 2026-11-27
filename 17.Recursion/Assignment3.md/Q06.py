"""Find the First Digit of a Number"""

def first_digit_finder(number):
    if number < 10:
        return number
    return (first_digit_finder(number // 10))

print(first_digit_finder(5837))
