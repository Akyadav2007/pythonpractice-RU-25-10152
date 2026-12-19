# Name: Your Name | Roll No: 001 | Unit: 2 | Question: 2.1 (helper module)
#Aman kumar ERP RU-25-10152
GST_RATE = 0.18


def get_discount_rate(subtotal):
    """Tiered discount based on the cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 500:
        return 0.05
    return 0.0


def compute_totals(subtotal):
    """Return (discount, gst, grand_total)."""
    discount = subtotal * get_discount_rate(subtotal)
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    return round(discount, 2), round(gst, 2), round(taxable + gst, 2)


def format_line(name, qty, price):
    return f"{name:<18}{qty:>5}{price:>10.2f}{qty * price:>12.2f}"
