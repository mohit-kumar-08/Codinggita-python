"""Use nonlocal to create a counter that returns 1, 2, 3 across three calls."""

def outer():
    count = 1
    def enclosing():
        nonlocal count
        count += 1
        def local():
            nonlocal count
            count += 1
            return count
        local()
        return count
    enclosing()
    return count

print(outer())
