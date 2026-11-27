"""Remove All Occurrences of a Character"""

result = ""
def remover(string, char):
    global result
    if string == "":
        return
    remover(string[:-1], char)
    if string[-1] == char:
        return
    result += string[-1]
    return result

print(remover("mississippi", "s"))
