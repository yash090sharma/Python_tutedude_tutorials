cart=[]
while True:
    try:
        user_input = input("Enter price:")
        if user_input =='q':
            break

        try:
            price = float(user_input)
        except ValueError:
            raise ValueError("ValueError:Invalid Input")

        if price<=0:
            raise ValueError("ValueError:Price cannot be 0 or negative")
        
        cart.append(price)


    except Exception as ex:
        print("Exception:",ex)

print("Total items:",len(cart))
print("Total Bill:", sum(cart))