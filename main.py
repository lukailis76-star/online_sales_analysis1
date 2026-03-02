from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Laptop", 1200, 5)
p2 = Product("Mouse", 20, 10)
p3 = Product("Keyboard", 50, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

print("Products:")
manager.show_products()

print("Total inventory value:", manager.total_value())