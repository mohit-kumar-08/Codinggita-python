"""Reverse a Number Without Converting It to a String"""

result = ""
def reverse(n):
    global result
    if n < 10:
        result += str(n)
        return result
    reverse(n // 10)
    result = str(n % 10) + result
    return result

print(reverse(4827))
