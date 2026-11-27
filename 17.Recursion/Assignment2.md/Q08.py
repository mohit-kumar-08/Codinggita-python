"""Convert a Decimal Number to Binary"""

result = ""
def num_to_bin(n):
    global result
    if n <= 1:
        return n
    result += str(num_to_bin(n // 2))
    if n % 2 == 0:
        result += "0"
    if n % 2 == 1:
        result += "1"

    return result

print(num_to_bin(13))

