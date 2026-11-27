"""Print a Message N Times"""

def repeater(msg, n):
    if n == 0:
        return
    n -= 1
    repeater(msg, n)
    print(msg)
    
repeater("Hello", 3)
