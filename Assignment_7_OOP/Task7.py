class Product:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        return f"Product Details:\n Name:{self.name}\nPrice:{self.price}\nCategory:{self.category}"

    def __add__(self,other):
        return f"{self.name}&{other.name}: Combined_price:{self.price}+{other.price}"


class Inventory:
    def __init__(self,products=[],quantity=[]):
        self.products = products
        self.quantity = quantity

    # def add_product(self,product,price):
    #     self.products.append({product:price})
    #     print(f"{[product,price]} added in Products list.")

    def add_product(self,product,number=0):
        self.products.append(product)
        self.quantity.append(number)
        print(f"{number} number of {product.name} added in Products list.")

    def remove_product(self,product):
        idx = self.products.index(product)
        self.products.remove(product)
        del self.quantity[idx]

        print(f"Removed:{product.name}")

    def get_total_value(self):
        total = 0
        for p in self.products:
            total +=p.price
        return total

    def show_all_products(self):
        for p in self.products:
            print(f"Product:{p.name},Price:{p.price},Quantity:{self.quantity[(self.products.index(p))]}")



class Store:
    def __init__(self,store_name,inventory):
        self.store_name = store_name
        self.inventory = inventory

    def add_new_product(self,name,price,category,quantity):
        new_product = Product(name,price,category)
        inventory.add_product(new_product,quantity)

    def show_summary(self):
        print(inventory.show_all_products())
        
inventory = Inventory()
Radhey_Shyam_Kirana_Store = Store("Radhey_Shyam_Kirana_Store",inventory)
Radhey_Shyam_Kirana_Store.add_new_product("Apple",50,"Fruit",10)
Radhey_Shyam_Kirana_Store.add_new_product("Potato",20,"Vegetable",12)
Radhey_Shyam_Kirana_Store.add_new_product("Bhindi",25,"vegetable",15)
Radhey_Shyam_Kirana_Store.show_summary()

print(Product("Apple",50,"Fruit") + Product("Potato",20,"Vegetable"))
