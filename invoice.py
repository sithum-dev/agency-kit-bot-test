def line_total(price, qty):
    return price * qty


def invoice_total(lines, discount_percent=0):
    """lines: list of (price, qty). The discount applies to the whole invoice."""
    total = 0
    for price, qty in lines:
        total += line_total(price, qty)
        total = total - total * discount_percent / 100
    return round(total, 2)
