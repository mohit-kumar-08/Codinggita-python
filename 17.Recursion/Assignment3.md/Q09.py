"""Count Vowels in a String"""

count = 0
index = 0
def vowel_counter(string):
    global count, index
    if string[index] == string[-1]:
        if string[index] in "aeiou":
            count += 1
        return
    if string[index] in "aeiou":
        count += 1
    index += 1
    vowel_counter(string)
    return count

print(vowel_counter("education"))
