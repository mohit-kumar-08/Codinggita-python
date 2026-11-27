"""Check Whether a Number Is a Prime Number"""

count = 0
num = 2
def prime_checker(n):
    global count, num
    if num ** 2 > n:
        return
    num += 1
    if n % num == 0:
        count += 1
    prime_checker(n)

    if count > 0:
        return False
    return True

print(prime_checker(29))
