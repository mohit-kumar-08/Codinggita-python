"""Write a nested function that reads a variable from its enclosing function."""

def outer():
    variable = "Hello"
    def inner():
        nonlocal variable
        print(variable)
    inner()

outer()
