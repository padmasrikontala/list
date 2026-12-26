products=[]
prices=[]
quantities=[]
n=int(input("enter no of products:"))
for i in range(n):
    name=input("enter product name:")
    price=int(input("price"))
    quantity=int(input("enter quantity:"))
    products.append(name)
    prices.append(price)
    quantities.append(quantity)
subtotal=0
for i in range(n):
        subtotal += prices[i] * quantities[i]
        discount=subtotal * 0.10
        finalbill=subtotal - discount
print("products:",products)
print("subtotal:",subtotal)
print("discount:",discount)
print("finalbill:",finalbill)