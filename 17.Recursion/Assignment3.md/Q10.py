"""Check Whether a String Is a Palindrome"""

result = True
i = 0
j = 0
def palindrome_checker(string):
    max_count = len(string) // 2
    global count, result, i, j
    if i >= max_count:
        return result
    i += 1
    j -= 1
    palindrome_checker(string)
    if string[i - 1] != string[j]:
        result = False
    return result

print(palindrome_checker("mohit"))
