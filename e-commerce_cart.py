def total(cart):
    total=0
    if(len(cart)<1):
        print("cart is empty")
    else:
        for key,value in cart.items():
            total+=int(value)
    if(len(cart)>5):
        total-=total*0.1
    return total
n=int(input("enter the cart size:"))        
shopping_cart={input("key:"):input("value:") for _ in range(n)}
totalp=total(shopping_cart)
print("Total Price:",totalp)
        
