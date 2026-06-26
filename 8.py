base_discount=0.05
def default_discount(price):
    return price-price*base_discount
def premium_discount(price):
    return price-price*0.2
print(default_discount(1000))
print(premium_discount(1000))