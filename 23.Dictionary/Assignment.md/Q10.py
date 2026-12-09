"""Given a list of words, count how many times each word appears. Print the word-count dictionary."""

list1 = ["apple", "pear", "apple", "mango", "pear", "apple"]
dict1 = {}
set1 = set(list1)
for i in set1:
    count = 0
    for j in list1:
        if i == j:
            count += 1
    else:
        dict1[i] = count
print(dict1)
