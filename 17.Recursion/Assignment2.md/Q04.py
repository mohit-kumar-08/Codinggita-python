"""Count a Character in a String"""


count = 0
def character_count(string, char):
    global count
    if string == "":
        return
    character_count(string[1:], char)
    if string[0] == char:
        count += 1
    return count

print(character_count("programming", "m"))
