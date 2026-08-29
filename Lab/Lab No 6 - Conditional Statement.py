# Lab No 6 - Conditional Statement
# Business-oriented decision-making example

# Input from user
sales = float(input("Enter total sales: "))

# Business rules
if sales >= 50000:
    commission = sales * 0.10
    print("Excellent performance! Bonus approved.")
    print("Commission earned:", commission)
elif sales >= 30000:
    commission = sales * 0.05
    print("Good performance! Moderate bonus awarded.")
    print("Commission earned:", commission)
else:
    commission = sales * 0.02
    print("Performance below target. Small commission awarded.")
    print("Commission earned:", commission)

print("Total sales processed:", sales)
