"""Create a function that returns another function. Explain which variable remains available and why."""

def outer():
    a = 267
    def inner():
        a = 753
        return a
    return inner()
print(outer())

# The variable of the function which is being returned remains available as the variable of this function is being returned
