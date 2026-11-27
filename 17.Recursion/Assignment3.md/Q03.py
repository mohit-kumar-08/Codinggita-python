"""Find the Sum of Odd Numbers from 1 to N"""

count = 0
result = 0
def even_printer(n):
    global count, result
    if count > n:
        return
    count += 1
    if count % 2 != 0:
        result += count
    even_printer(n)
    return result
    

print(even_printer(7))
