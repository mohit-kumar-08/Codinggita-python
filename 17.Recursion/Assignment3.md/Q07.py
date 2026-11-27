"""Check Whether a Number Contains a Digit"""

result = False
def checker(number, target):
    global result
    if number < 10:
        if number == target:
            result = True
        return
    if number % 10 == target:
        result = True
    checker(number // 10, target)
    return result

print(checker(4826, 8))
