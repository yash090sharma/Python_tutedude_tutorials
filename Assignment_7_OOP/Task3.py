from Task1 import Product      # creates apple and banana objects also from Task1.py

# class Product:
#     def __init__(self,name,price,category):
#         self.name = name
#         self.price = price
#         self.category = category

#     def get_info(self):
#         return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}"

class ElectronicProduct(Product):
    def __init__(self,name,price,category,warranty_years):
        super().__init__(name,price,category)
        self.warranty_years = warranty_years

    def get_info(self):
        return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}\nWarranty_years:{self.warranty_years}"



laptop = ElectronicProduct("Laptop",50000,"Device",2)
laptop.name
laptop.price
print(laptop.get_info())