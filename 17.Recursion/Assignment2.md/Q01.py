"""Sum of Digits at Even Positions"""


def even_sum(n):
    if n < 10:
        return n
    
    return ((n // 10) % 10) + even_sum(n // 100)


print(even_sum(583246))
