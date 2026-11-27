"""Calculate the Final Price"""

final_price = lambda price, discount : price - (price * discount / 100)
print(final_price(1000, 10))
