"""Check Whether a String Contains Only Digits"""

result = True
def digit_checker(n):
    global result
    if n == "":
        return ""
    digit_checker(n[1:])
    if not(48 <= ord(n[:1]) <= 57):
        result = False
    return result

print(digit_checker("5a0291"))
