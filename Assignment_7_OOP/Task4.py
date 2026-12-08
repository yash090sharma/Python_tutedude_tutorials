#from Task1 import Product
class Product:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}"

class Laptop(Product):
    def __init__(self,name,price,category,warranty_years,colour):
        super().__init__(name,price,category)
        self.warranty_years = warranty_years
        self.colour = colour

    def get_info(self):
        return f"Laptop model details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}\nWarranty:{self.warranty_years} Years\nColour:{self.colour}\n"




class Mobile(Product):
    def __init__(self,name,price,category,warranty_years,colour):
        super().__init__(name,price,category)
        self.warranty_years = warranty_years
        self.colour = colour

    def get_info(self):
        return f"Mobile model details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}\nWarranty:{self.warranty_years} Years\nColour:{self.colour}\n"


macbook = Laptop("Macbook Pro",200000,"Premium",3,"Silver")
asus = Laptop("Tuf gaming",100000,"Gaming",2,"Black")

iphone17 = Mobile("Iphone_17",99000,"Premium",2,"Blue")
op_nord = Mobile("OnePlus Nord",35000,"Budget",2,"Black")

Device_list = [macbook,asus,iphone17,op_nord]
for device in Device_list:
    print(device.get_info())