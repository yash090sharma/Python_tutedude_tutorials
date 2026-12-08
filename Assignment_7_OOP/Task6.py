class Product:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}"

    def __str__(self):
        return f"Product({self.name},{self.price},{self.category})"

    def __add__(self,other):
        combined_price = self.price+other.price
        return combined_price


product1 = Product("Apple",50,"fruit")
product2 = Product("Banana",25,"fruit")

combined_product = product1+product2
print(combined_product)

print(product1)
print(product2)

