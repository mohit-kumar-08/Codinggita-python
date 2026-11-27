"""Find the Length of a String"""

index = 0
length = 0
def length_finder(string):
    global index, length
    if string[index] == string[-1]:
        length += 1
        return
    index += 1
    length += 1
    length_finder(string)
    return length

print(length_finder("coding"))
