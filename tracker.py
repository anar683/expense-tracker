
print("Expense Tracker Started")

expenses = []

for i in range(3):

    amount = int(input("Enter amount: "))

    category = input("Enter category: ")

    expenses.append((amount, category))

print("\nAll Expenses:")

for expense in expenses:
    print(expense[1], "-", expense[0])

total = 0

for expense in expenses:
    total = total + expense[0]

print("\nTotal Expense:", total)

