"""Count up"""

count = 0

# def count_up(n):
#     global count
#     if n == count:
#         return 0
#     count_up(n - 1)
#     print(n)
#     count += 1

# count_up(5)

def count_up(n, count):
    if count == n:
        return
    count += 1
    print(count)
    count_up(n, count)
count_up(4, count)
