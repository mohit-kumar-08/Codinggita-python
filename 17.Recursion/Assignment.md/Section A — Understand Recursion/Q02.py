"""Find the base case"""

def total(n):
    if n == 0:           # n == 0 is the base case
        return 0

    return n + total(n - 1)

# if n > 0 => the recursion stop because the value of n decrease by 1 each time a function run, and value of n become equal to base case value

# if n < 0 => the recrusion stop because the function run for infinite time which cause it to raise recrussion error.

