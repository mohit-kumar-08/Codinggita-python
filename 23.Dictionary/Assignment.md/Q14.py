"""Given a dictionary of products and prices, print the names of all products whose price is at least the given minimum. Print the names in alphabetical order, one per line."""

dict1 = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
minimum_price = int(input("Enter minimum price: "))
for key in dict1:
    if dict1[key] >= minimum_price:
        print(key)
