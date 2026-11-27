"""Predict the output:"""

value = 100
def test():
    value = 200
    print(value)
test()
print(value)


# Output :- 
# 200
# 100