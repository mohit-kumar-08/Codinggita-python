"""Find the Greatest Common Divisor"""
factor = 1
count = 1
def gcd(n1, n2):
    global count, factor
    if n1 > n2:
        min_n = n2
    else:
        min_n = n1
    if count == min_n:
        return factor
    count += 1
    if n1 % count == 0 and n2 % count == 0:
        factor = count
    gcd(n1, n2)
    
    return factor

print(gcd(48, 18))
