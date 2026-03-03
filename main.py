from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

p1 = Product("Gaming Laptop", 1500, 3)
p2 = Product("Mouse", 20, 10)
p3 = Product("Keyboard", 50, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

cart = Cart()

cart.add_to_cart(p1)
cart.add_to_cart(p2)
cart.add_to_cart(p3)

print("Cart items:")
cart.show_cart()

print("Total to pay:", cart.total_price())


