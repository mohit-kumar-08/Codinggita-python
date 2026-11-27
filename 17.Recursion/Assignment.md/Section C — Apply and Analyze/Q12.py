"""Reverse a number as a string"""

def reverse_text(text):
    if text == "":
        return ""
    return text[-1] + reverse_text(text[:-1])

print(reverse_text("cat"))
