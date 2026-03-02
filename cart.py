from cart import Cart

class Cart:
    
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        self.cart_items.append(product)

    def show_cart(self):
        for product in self.cart_items:
            print(f"{product.name} - {product.price}")

    def total_price(self):
        total = 0
        for product in self.cart_items:
            total += product.price
        return total
    
    cart = Cart()

cart.add_to_cart(p1)
cart.add_to_cart(p2)
cart.add_to_cart(p3)

print("\nCart items:")
cart.show_cart()

print("Total to pay:", cart.total_price())