# Lab No 7 - For Loop Exercise
# Exercise 1 - Process Customer Orders

# List of order amounts
orders = [1200, 800, 1500, 950, 2000, 600]

print("Order Processing Results\n")

for amount in orders:
    if amount >= 1000:
        print(f"Order amount: ₹{amount} -> Free delivery")
    else:
        print(f"Order amount: ₹{amount} -> Delivery charges apply")

print("\nAll orders processed.")
