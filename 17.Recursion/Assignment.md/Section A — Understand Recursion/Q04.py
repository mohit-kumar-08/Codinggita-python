"""Print or return?"""

def answer(n):
    if n == 0:
        return 0

    n + answer(n - 1)

print(answer(3))

# It will result in an error as n is of int datatype whereas answer(n - 1) is of NoneType datatype.
