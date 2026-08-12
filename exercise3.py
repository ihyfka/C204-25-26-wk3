expenses = {}
log = []

while True:
    category = input("Enter category: ")
    if category.lower() == "done":
        break

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            raise ValueError
    except:
        print("Invalid amount")
        continue

    expenses[category] = expenses.get(category, 0) + amount
    log.append((category, amount, expenses[category]))

print("\nExpense Summary")
print("-" * 30)

total = 0
for cat, amt in expenses.items():
    print(f"{cat:<15} {amt:>10.2f}")
    total += amt

print("-" * 30)
print(f"{'Total':<15} {total:>10.2f}")

highest = max(expenses, key=expenses.get)
print(f"Highest spending: {highest}")

with open("expenses.txt", "a") as f:
    for entry in log:
        f.write(f"{entry[0]} | ${entry[1]} | ${entry[2]}\n")