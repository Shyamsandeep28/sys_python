def make_payment(payment_type, amount):

    if payment_type == "upi":
        print(f"Paid ₹{amount} using UPI")

    elif payment_type == "card":
        print(f"Paid ₹{amount} using Credit Card")

    elif payment_type == "paypal":
        print(f"Paid ₹{amount} using PayPal")

    else:
        print("Invalid payment method")


payment_type = input("Enter payment method (upi/card/paypal): ")

amount = int(input("Enter amount: "))

make_payment(payment_type, amount)