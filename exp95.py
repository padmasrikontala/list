products = ["Pen", "Book", "Pencil"]
stock = [50, 30, 40]

name = input("Enter product name: ")
quantity = int(input("Enter quantity sold: "))

if name in products:
    index = products.index(name)

    if quantity <= stock[index]:
        stock[index] -= quantity
        print("Stock updated")
    else:
        print("Insufficient stock")
else:
    print("Product not found")

print("Products:", products)
print("Stock:", stock)