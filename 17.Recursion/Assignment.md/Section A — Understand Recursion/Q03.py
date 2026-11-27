"""Find the bug"""

def count(n):
    if n == 0:
        return

    count(n + 1)

# This function does not reach its base case when called with count(2), because value of n increase by 1 for every function call but value of n is aleardy greater than base case value and it can't reach base case so it will cause recrusion error
