class UPIPayment:

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class CreditCardPayment:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class PayPalPayment:

    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal")


class ShoppingCart:

    def __init__(self, payment_strategy):
        self.payment_strategy = payment_strategy

    def checkout(self, amount):
        self.payment_strategy.pay(amount)


pay = PayPalPayment()

cart = ShoppingCart(pay)

cart.checkout(1000)