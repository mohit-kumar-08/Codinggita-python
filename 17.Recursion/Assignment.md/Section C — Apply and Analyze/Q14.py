"""Find the maximum digit"""


def max_digit(n):
    if n == 0:
        return 0
    num1 = n % 10
    num2 = max_digit(n // 10)
    if num1 > num2:
        return num1
    return num2

print(max_digit(4729))
