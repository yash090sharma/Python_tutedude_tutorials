prices = [120,350,'abc',500,-200,800]
total=0
for price in prices:
    try:
        if price<0:
            raise ValueError("price cannot be negative")
        else:
            total+=price
    except TypeError as ex:
        print(ex)
    except ValueError as e:
        print(e)
print("Total Price:",total)

