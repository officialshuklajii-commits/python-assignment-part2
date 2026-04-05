# ============================================================
# Part 2: Data Structures
# Theme : Restaurant Menu & Order Management System
# Author: Gaurav Anand Shukla | ID: BITSoM_BA_25111017
# File  : part2_order_system.py
# ============================================================

import copy

# ============================================================
# PROVIDED DATA — do NOT modify
# ============================================================

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price": 40.0,  "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price": 90.0,  "available": True},
    "Rasgulla":       {"category": "Desserts",  "price": 80.0,  "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock": 8,  "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock": 6,  "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock": 5,  "reorder_level": 2},
    "Rasgulla":       {"stock": 4,  "reorder_level": 3},
    "Ice Cream":      {"stock": 7,  "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# ============================================================
# TASK 1 — Explore the Menu (5 marks)
# ============================================================

print("\n" + "=" * 55)
print(" TASK 1 — Explore the Menu")
print("=" * 55)

# 1. Print full menu grouped by category
categories = []
for item_info in menu.values():
    if item_info["category"] not in categories:
        categories.append(item_info["category"])

for cat in categories:
    print(f"\n===== {cat} =====")
    for item_name, item_info in menu.items():
        if item_info["category"] == cat:
            avail = "[Available]" if item_info["available"] else "[Unavailable]"
            print(f"  {item_name:<18} ₹{item_info['price']:<8.2f} {avail}")

# 2. Dictionary-method computations
total_items     = len(menu)
available_items = sum(1 for v in menu.values() if v["available"])
most_expensive  = max(menu, key=lambda k: menu[k]["price"])
under_150       = {k: v["price"] for k, v in menu.items() if v["price"] < 150}

print(f"\nTotal items on menu       : {total_items}")
print(f"Total available items     : {available_items}")
print(f"Most expensive item       : {most_expensive} (₹{menu[most_expensive]['price']:.2f})")
print(f"Items priced under ₹150   :")
for name, price in under_150.items():
    print(f"  {name} — ₹{price:.2f}")

# ============================================================
# TASK 2 — Cart Operations (8 marks)
# ============================================================

print("\n" + "=" * 55)
print(" TASK 2 — Cart Operations")
print("=" * 55)

cart = []


def add_to_cart(item_name, quantity=1):
    """Add an item to the cart, increasing quantity if already present."""
    if item_name not in menu:
        print(f"  ✗ '{item_name}' does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"  ✗ '{item_name}' is currently unavailable.")
        return
    # Check if already in cart → increase quantity
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f"  ✓ Updated '{item_name}' quantity to {entry['quantity']}.")
            return
    # New item
    cart.append({"item": item_name, "quantity": quantity, "price": menu[item_name]["price"]})
    print(f"  ✓ Added '{item_name}' x{quantity} to cart.")


def remove_from_cart(item_name):
    """Remove an item from the cart by name."""
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"  ✓ Removed '{item_name}' from cart.")
            return
    print(f"  ✗ '{item_name}' is not in the cart.")


def update_quantity(item_name, new_quantity):
    """Update the quantity of an item already in the cart."""
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_quantity
            print(f"  ✓ '{item_name}' quantity updated to {new_quantity}.")
            return
    print(f"  ✗ '{item_name}' is not in the cart.")


def print_cart_state():
    if not cart:
        print("  Cart is empty.")
    else:
        for entry in cart:
            print(f"    {entry['item']} x{entry['quantity']} @ ₹{entry['price']:.2f}")


# Simulate the required sequence
print("\n--- Simulating cart operations ---")

print("\n> Add 'Paneer Tikka' x2")
add_to_cart("Paneer Tikka", 2)
print_cart_state()

print("\n> Add 'Gulab Jamun' x1")
add_to_cart("Gulab Jamun", 1)
print_cart_state()

print("\n> Add 'Paneer Tikka' x1 (should update quantity to 3)")
add_to_cart("Paneer Tikka", 1)
print_cart_state()

print("\n> Try to add 'Mystery Burger' (does not exist in menu)")
add_to_cart("Mystery Burger")
print_cart_state()

print("\n> Try to add 'Chicken Wings' (unavailable)")
add_to_cart("Chicken Wings")
print_cart_state()

print("\n> Remove 'Gulab Jamun'")
remove_from_cart("Gulab Jamun")
print_cart_state()

# Final Order Summary
print("\n" + "=" * 36)
print("========== Order Summary ==========")
print("=" * 36)
subtotal = 0.0
for entry in cart:
    line_total = entry["quantity"] * entry["price"]
    subtotal  += line_total
    print(f"  {entry['item']:<18} x{entry['quantity']}  ₹{line_total:.2f}")
print("-" * 36)
gst          = round(subtotal * 0.05, 2)
total_payable = round(subtotal + gst, 2)
print(f"  {'Subtotal:':<28} ₹{subtotal:.2f}")
print(f"  {'GST (5%):':<28} ₹{gst:.2f}")
print(f"  {'Total Payable:':<28} ₹{total_payable:.2f}")
print("=" * 36)

# ============================================================
# TASK 3 — Inventory Tracker with Deep Copy (6 marks)
# ============================================================

print("\n" + "=" * 55)
print(" TASK 3 — Inventory Tracker with Deep Copy")
print("=" * 55)

# 1. Deep copy inventory before making any changes
inventory_backup = copy.deepcopy(inventory)

# Demonstrate: manually change one stock value in inventory only
print("\n[Demo] Changing 'Garlic Naan' stock from 30 → 99 in inventory only.")
inventory["Garlic Naan"]["stock"] = 99
print(f"  inventory['Garlic Naan']['stock']        = {inventory['Garlic Naan']['stock']}")
print(f"  inventory_backup['Garlic Naan']['stock'] = {inventory_backup['Garlic Naan']['stock']}  ← backup is unaffected ✓")

# Restore inventory to original state before continuing
inventory["Garlic Naan"]["stock"] = 30
print("[Demo] Restored 'Garlic Naan' stock back to 30.")

# 2. Simulate order fulfilment: deduct cart quantities from inventory
print("\nSimulating order fulfilment (deducting cart quantities from inventory)...")
for entry in cart:
    item_name = entry["item"]
    qty_needed = entry["quantity"]
    if item_name in inventory:
        available_stock = inventory[item_name]["stock"]
        deduct = min(qty_needed, available_stock)
        inventory[item_name]["stock"] -= deduct
        if deduct < qty_needed:
            print(f"  ⚠ Warning: Only {available_stock} unit(s) of '{item_name}' available; deducted {deduct}.")
        else:
            print(f"  ✓ Deducted {deduct} unit(s) of '{item_name}'.")

# 3. Reorder alerts
print("\nReorder Alerts:")
for item_name, info in inventory.items():
    if info["stock"] <= info["reorder_level"]:
        print(f"  ⚠ Reorder Alert: {item_name} — Only {info['stock']} unit(s) left "
              f"(reorder level: {info['reorder_level']})")

# 4. Print both to confirm they differ
print("\nFinal comparison (inventory vs inventory_backup):")
print(f"  {'Item':<18} {'Current Stock':>15} {'Backup Stock':>13}")
print("  " + "-" * 50)
for item_name in inventory:
    cur = inventory[item_name]["stock"]
    bak = inventory_backup[item_name]["stock"]
    diff = " ← changed" if cur != bak else ""
    print(f"  {item_name:<18} {cur:>15} {bak:>13}{diff}")

# ============================================================
# TASK 4 — Daily Sales Log Analysis (6 marks)
# ============================================================

print("\n" + "=" * 55)
print(" TASK 4 — Daily Sales Log Analysis")
print("=" * 55)


def compute_revenue_per_day(log):
    return {date: sum(o["total"] for o in orders) for date, orders in log.items()}


# 1. Revenue per day
revenue_per_day = compute_revenue_per_day(sales_log)
print("\nRevenue per day:")
for date, rev in revenue_per_day.items():
    print(f"  {date} : ₹{rev:.2f}")

# 2. Best-selling day
best_day = max(revenue_per_day, key=lambda d: revenue_per_day[d])
print(f"\nBest-selling day : {best_day} (₹{revenue_per_day[best_day]:.2f})")

# 3. Most ordered item (by number of individual orders it appears in)
item_order_count = {}
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_order_count[item] = item_order_count.get(item, 0) + 1
most_ordered = max(item_order_count, key=lambda k: item_order_count[k])
print(f"Most ordered item: {most_ordered} (appears in {item_order_count[most_ordered]} orders)")

# 4. Add a new day to sales_log then reprint
print("\n--- Adding new day: 2025-01-05 ---")
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                      "total": 260.0},
]

revenue_per_day = compute_revenue_per_day(sales_log)
print("\nUpdated revenue per day:")
for date, rev in revenue_per_day.items():
    print(f"  {date} : ₹{rev:.2f}")

best_day = max(revenue_per_day, key=lambda d: revenue_per_day[d])
print(f"\nUpdated best-selling day: {best_day} (₹{revenue_per_day[best_day]:.2f})")

# 5. Numbered list of ALL orders using enumerate
print("\nNumbered list of all orders:")
counter = 1
for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"  {counter}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        counter += 1
