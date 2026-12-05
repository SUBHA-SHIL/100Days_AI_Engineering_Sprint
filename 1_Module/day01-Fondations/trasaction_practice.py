transactions = [
    {"id": 1, "category": "Food", "amount": 500},
    {"id": 2, "category": "Travel", "amount": 1200},
    {"id": 3, "category": "Food", "amount": 300},
    {"id": 4, "category": "Shopping", "amount": 2000},
    {"id": 5, "category": "Travel", "amount": 800},
    {"id": 6, "category": "Food", "amount": 700}
]

# Task 1 -- Display transaction
for transac in transactions:
    print(transac["id"], transac["category"], transac["amount"])

# Task 2 -- Calculate Total
def calculate_total(total_amount):
    total = 0
    for transaction in total_amount:
        total += transaction.get("amount", 0)
    return total
print(calculate_total(transactions))

# Calculate Average
def calculate_average(total_avg):
    avg = 0
    total = 0
    for trans in total_avg:
        total += trans.get("amount", 0)
        avg = total/len(total_avg)
    return avg

print(calculate_average(transactions))

#  Filer expensive transactions
def filter_by_price(exp_transac):
    expensive = []
    for amount in exp_transac:
        if amount["amount"] > 800:
            expensive.append(amount)
    return expensive
    
print(filter_by_price(transactions))

# Filter by category
def filter_by_category(transactions, category):
    pass

# Category totals
def category_totals(transaction):
    pass

# Apply 10% increase
def apply_increase(transactions):
    pass
