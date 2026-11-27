"""Print Even Numbers from 2 to N"""

count = 0
def even_printer(n):
    global count
    if count > n:
        return
    count += 1
    if count % 2 == 0:
        print(count, end = " ")
    even_printer(n)
    

even_printer(10)
