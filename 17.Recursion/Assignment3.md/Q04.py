"""Count How Many Times a Digit Appears"""


count = 0
def counter(number, target):
    global count
    number = str(number)
    if number == "":
        return
    if number[0] == str(target):
        count += 1
    counter(number[1:], target)
    return count

print(counter(52525, 5))
