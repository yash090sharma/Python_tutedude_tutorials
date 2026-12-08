class Product:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}"


Apple = Product("Apple",50,"Fruit")
Potato = Product("Potato",20,"Vegetable")

print(Apple.get_info())
print(Potato.get_info())