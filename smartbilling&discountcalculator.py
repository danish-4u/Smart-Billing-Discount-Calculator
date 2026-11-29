# Collect all items
def take_items():
    names     = []
    quantities = []
    prices    = []
    subtotal  = 0

    print("\n===== Smart Billing System =====")
    print("Type item name (or 'done' to finish)\n")

    while True:
        name = input("Item name : ")
        if name.lower() == "done":
            break
        qty   = int(input("Quantity  : "))
        price = float(input("Price/unit: ₹"))
        names.append(name)
        quantities.append(qty)
        prices.append(price)
        subtotal += qty * price
        print()

    return names, quantities, prices, subtotal

# Calculate discount, GST, total
def calculate_bill(subtotal):
    if subtotal >= 5000:
        disc_pct = 15
    elif subtotal >= 2500:
        disc_pct = 10
    elif subtotal >= 1000:
        disc_pct = 5
    else:
        disc_pct = 0

    disc_amt = (disc_pct / 100) * subtotal
    after_disc = subtotal - disc_amt
    gst_amt  = 0.05 * after_disc
    total    = after_disc + gst_amt
    return disc_pct, disc_amt, gst_amt, total

# Print bill 
def save_bill(names, quantities, prices, subtotal, disc_pct, disc_amt, gst_amt, total):
    lines = []
    lines.append("=" * 40)
    lines.append("     SMART BILLING SYSTEM       ")
    lines.append("=" * 40)
    lines.append(f"{"ITEM":<18} {"QTY":>4} {"PRICE":>8} {"AMOUNT":>8}")
    lines.append("-" * 40)
    for i in range(len(names)):
        amt = quantities[i] * prices[i]
        lines.append(f"{names[i]:<18} {quantities[i]:>4} {prices[i]:>8.2f} {amt:>8.2f}")
    lines.append("-" * 40)
    lines.append(f"{"Subtotal":<30} {subtotal:>8.2f}")
    lines.append(f"{"Discount (" + str(disc_pct) + "%)":<30} -{disc_amt:>7.2f}")
    lines.append(f"{"GST (5%)":<30} +{gst_amt:>7.2f}")
    lines.append("=" * 40)
    lines.append(f"{"TOTAL PAYABLE":<30} {total:>8.2f}")
    lines.append("=" * 40)

    for line in lines:
        print(line)

    with open("bill.txt", "w") as f:
        for line in lines:
            f.write(line + "\n")
    print("\nBill saved to bill.txt")


names, quantities, prices, subtotal = take_items()
disc_pct, disc_amt, gst_amt, total  = calculate_bill(subtotal)
save_bill(names, quantities, prices, subtotal, disc_pct, disc_amt, gst_amt, total)
