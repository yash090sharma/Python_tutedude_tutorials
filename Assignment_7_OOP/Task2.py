class Product:
    def __init__(self,name,price,category):
        self.name = name
        self.__price = price
        self.category = category

    #getter method
    def get_price(self):
        print(f"Price:{self.__price}")

    #setter method
    def set_price(self,new_price):
        if new_price>0:
            self.__price = new_price
            print(f"New_price of {self.name} is {self.__price}")
        else:
            print("Invalid new price.")

apple = Product("Apple",50,"Fruit")
banana = Product("Banana",25,"Fruit")

print(apple.name)
apple.get_price()
apple.set_price(60)