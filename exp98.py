descriptions = []
amounts = []

n = int(input("Enter number of expenses: "))

for i in range(n):
    name = input("Enter expense description: ")
    amount = float(input("Enter amount: "))

    descriptions.append(name)
    amounts.append(amount)

total = sum(amounts)

print("Expense Details:")

for i in range(n):
    print(descriptions[i], amounts[i])

print("Total Expenses:", total)