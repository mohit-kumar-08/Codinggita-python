"""Given a dictionary of item names and prices, print the total price of all items."""

dict1 = {'book': 120, 'pen': 15, 'bag': 500}
total_price = 0
for key in dict1:
    total_price += dict1[key]
print(total_price)
