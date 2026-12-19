# Name: Your Name | Roll No: 001 | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
#Aman kumar ERP RU-25-10152

from email import utils
import math
from datetime import datetime
import billing_utils as bu
 
# Nested dictionary inventory: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Notebook",     "price": 60.0,   "stock": 50, "category": "Stationery"},
    "P102": {"name": "Pen Pack",     "price": 120.0,  "stock": 30, "category": "Stationery"},
    "P201": {"name": "Headphones",   "price": 1500.0, "stock": 10, "category": "Electronics"},
    "P202": {"name": "USB Cable",    "price": 250.0,  "stock": 25, "category": "Electronics"},
    "P301": {"name": "Water Bottle", "price": 350.0,  "stock": 40, "category": "Home"},
}

promo_categories = {"Electronics", "Home"}   # promotional categories (a set)
cart = []                                    # list of [code, qty]
purchased_categories = set()                 # unique purchased categories


def add_to_cart():
    code = input("Enter product code: ").upper()
    if code not in inventory:
        print("Product not found.")
        return
    qty = int(input("Quantity: "))
    if qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid quantity or insufficient stock.")
        return
    cart.append([code, qty])
    purchased_categories.add(inventory[code]["category"])
    print(f"Added {qty} x {inventory[code]['name']} to cart.")


def checkout():
    if not cart:
        print("Cart is empty.")
        return

    print("\n" + "=" * 60)
    print("STORE INVOICE")
    print("Date & Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 60)
    print(f"{'Item':<18}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    print("-" * 60)

    subtotal = 0.0
    for code, qty in cart:
        item = inventory[code]
        print(bu.format_line(item["name"], qty, item["price"]))
        subtotal += qty * item["price"]
        item["stock"] -= qty                 # update stock

    discount, gst, total = bu.compute_totals(subtotal)
    print("-" * 60)
    print(f"{'Subtotal':>45}{subtotal:>15.2f}")
    print(f"{'Discount':>45}{-discount:>15.2f}")
    print(f"{'GST (18%)':>45}{gst:>15.2f}")
    print(f"{'Grand Total':>45}{total:>15.2f}")
    print(f"{'Rounded Total':>45}{math.ceil(total):>15}")
    print("=" * 60)

    cart.clear()


def set_analysis():
    promo_hits = purchased_categories & promo_categories
    non_promo = purchased_categories - promo_categories
    print("\nUnique purchased categories :", purchased_categories or "None")
    print("Promotional categories bought:", promo_hits or "None")
    print("Non-promotional categories  :", non_promo or "None")


def main():
    while True:
        print("\n1. Add item  2. View cart  3. Checkout  4. Category analysis  0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_to_cart()
        elif choice == "2":
            print("Cart:", cart if cart else "Empty")
        elif choice == "3":
            checkout()
        elif choice == "4":
            set_analysis()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
