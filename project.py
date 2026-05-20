import math
import random
import datetime
import re

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total_value(self):
        return self.price * self.quantity

    def apply_discount(self, percent):
        self.price = round(self.price * (1 - percent / 100), 2)

    def __str__(self):
        return f"{self.name} | Price: {self.price} | quantity: {self.quantity}"


class Electronics(Product):
    def __init__(self, name, price, quantity, warranty):
        super().__init__(name, price, quantity)
        self.warranty = warranty

    def get_warranty_info(self):
        return f"{self.name} has a {self.warranty}-month warranty."

    def __str__(self):
        return super().__str__() + f" | Warranty: {self.warranty}month"


def calculate_total(cart):
    return round(sum(p * q for p, q in cart), 2)


def estimate_shipping(distance_km):
    return math.ceil(distance_km / 300)


def generate_promo():
    return "SALE" + str(random.randint(100, 999))


def validate_email(email):
    return bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$', email))


def validate_phone(phone):
    return bool(re.match(r'^\+?\d[\d\s\-]{6,14}$', phone))


def mask_card(card):
    digits = re.sub(r'\D', '', card)
    return '*' * (len(digits) - 4) + digits[-4:]


catalogue = [
    Electronics("Laptop", 899.99, 10, 24),
    Electronics("Headphones", 59.99, 30, 12),
    Product("USB Hub", 24.99, 50),
    Product("Mouse Pad", 14.99, 100),
]


def show_catalogue(products):
    print("\n" + "=" * 40)
    print("  E-SHOP — PRODUCTS".upper())
    print("=" * 40)
    for i, p in enumerate(products, 1):
        print(f"  {i}. {p}")
    print("=" * 40)


def save_order(customer, items, total):
    filename = "orders.txt"
    date = datetime.date.today()
    with open(filename, "a") as f:
        f.write(f"\n[{date}] {customer}\n")
        for name, qty, price in items:
            f.write(f"  {name} x{qty} = {price}\n")
        f.write(f"  TOTAL: {total}\n")
    print(f"Order saved to {filename}")


def load_orders():
    try:
        with open("orders.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No orders yet.")


def main():
    print("\nWelcome to the E-Shop!")

    while True:
        email = input("Your email: ")
        if validate_email(email):
            break
        print("Invalid email, try again.")

    while True:
        phone = input("Your phone: ")
        if validate_phone(phone):
            break
        print("Invalid phone, try again.")

    name = email.split("@")[0]
    print(f"\nHello, {name}!")

    show_catalogue(catalogue)

    cart_items = []
    while True:
        choice = input("\nProduct number (0 to finish): ")

        if choice == "0":
            break
        if not choice.isdigit() or not (1 <= int(choice) <= len(catalogue)):
            print("Invalid choice.")
            continue

        product = catalogue[int(choice) - 1]
        qty = int(input("Quantity: "))
        cart_items.append((product.name, qty, round(product.price * qty, 2)))

    if not cart_items:
        print("Cart is empty. Bye!")
        return

    pairs = [(price / qty, qty) for _, qty, price in cart_items]
    total = calculate_total(pairs)
    print(f"\nSubtotal: {total}")

    disc = int(input("Discount % (0 if none): "))
    if disc > 0:
        if disc > 50:
            print("Max discount is 50%.")
            disc = 50
        total = round(total * (1 - disc / 100), 2)
        print(f"After discount: {total}")

    km = int(input("Delivery distance (km): "))
    days = estimate_shipping(km)
    print(f"Estimated delivery: {days} day(s)")

    card = input("Card number: ")
    print(f"Paying with card: {mask_card(card)}")

    save_order(name, cart_items, total)

    print(f"Your next promo code: {generate_promo()}")
    print("\nThank you for your order!")

    if input("\nShow order history? (y/n): ") == "y":
        load_orders()


main()