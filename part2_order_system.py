# ============================================================
# Part 2: Data Structures
# Theme : Restaurant Menu & Order Management System
# Author: Gaurav Anand Shukla  |  ID: BITSoM_BA_25111017
# File  : part2_order_system.py
# ============================================================
# This script builds a Restaurant Order Management System
# entirely using Python's core data structures — lists,
# dictionaries, and nested combinations of both.
# ============================================================

import copy   # needed for deep copy in Task 3

# ============================================================
# PROVIDED DATA — copied exactly as given; do NOT modify
# ============================================================

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],           "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],               "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],         "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],              "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],            "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],              "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],         "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],            "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"],  "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],           "total": 270.0},
    ],
}


# ============================================================
# TASK 1 — Explore the Menu  (5 marks)
# ============================================================

print("\n" + "=" * 60)
print("  TASK 1 — Explore the Menu")
print("=" * 60)

# --- Part 1: Print full menu grouped by category ---
# Collect unique categories while preserving insertion order
categories = []
for details in menu.values():
    if details["category"] not in categories:
        categories.append(details["category"])

for category in categories:
    print(f"\n===== {category} =====")
    for item_name, details in menu.items():
        if details["category"] == category:
            availability = "[Available]" if details["available"] else "[Unavailable]"
            print(f"  {item_name:<18}  ₹{details['price']:<8.2f} {availability}")

# --- Part 2: Summary statistics using dictionary methods ---
total_items     = len(menu)
available_items = sum(1 for v in menu.values() if v["available"])
most_expensive  = max(menu, key=lambda k: menu[k]["price"])
items_under_150 = {k: v["price"] for k, v in menu.items() if v["price"] < 150}

print(f"\nTotal items on menu     : {total_items}")
print(f"Total available items   : {available_items}")
print(f"Most expensive item     : {most_expensive}  (₹{menu[most_expensive]['price']:.2f})")
print(f"Items priced under ₹150 :")
for name, price in items_under_150.items():
    print(f"  - {name} (₹{price:.2f})")


# ============================================================
# TASK 2 — Cart Operations  (8 marks)
# ============================================================

print("\n" + "=" * 60)
print("  TASK 2 — Cart Operations")
print("=" * 60)

# Cart is represented as a list of dictionaries; starts empty
cart = []


def add_to_cart(item_name, quantity=1):
    """
    Add an item to the cart or increase its quantity if already present.
    Checks:
      - Item must exist in the menu.
      - Item must be marked as available.
      - If already in cart, increase quantity (no duplicate entries).
    """
    if item_name not in menu:
        print(f"  ✗ '{item_name}' does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"  ✗ '{item_name}' is currently unavailable.")
        return
    # If already in cart → update quantity
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f"  ✓ '{item_name}' already in cart. "
                  f"Quantity updated to {entry['quantity']}.")
            return
    # New item → create a fresh entry
    cart.append({
        "item":     item_name,
        "quantity": quantity,
        "price":    menu[item_name]["price"]
    })
    print(f"  ✓ Added '{item_name}' ×{quantity} to cart.")


def remove_from_cart(item_name):
    """Remove an item from the cart by name."""
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"  ✓ Removed '{item_name}' from cart.")
            return
    print(f"  ✗ '{item_name}' is not in the cart.")


def update_quantity(item_name, quantity):
    """Update the quantity of an existing item in the cart."""
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = quantity
            print(f"  ✓ '{item_name}' quantity set to {quantity}.")
            return
    print(f"  ✗ '{item_name}' is not in the cart.")


def print_cart_state():
    """Display the current contents of the cart."""
    if not cart:
        print("    [Cart is empty]")
    else:
        for entry in cart:
            line_total = entry["price"] * entry["quantity"]
            print(f"    {entry['item']:<22} ×{entry['quantity']}   ₹{line_total:.2f}")


def print_order_summary():
    """Print the final Order Summary with subtotal, 5% GST and total payable."""
    print("\n" + "=" * 38)
    print("======== Order Summary ========")
    subtotal = 0.0
    for entry in cart:
        line_total  = entry["price"] * entry["quantity"]
        subtotal   += line_total
        print(f"  {entry['item']:<20} x{entry['quantity']}   ₹{line_total:.2f}")
    gst           = round(subtotal * 0.05, 2)
    total_payable = round(subtotal + gst, 2)
    print("-" * 38)
    print(f"  {'Subtotal:':<28} ₹{subtotal:.2f}")
    print(f"  {'GST (5%):':<28} ₹{gst:.2f}")
    print(f"  {'Total Payable:':<28} ₹{total_payable:.2f}")
    print("=" * 38)


# --- Simulate the required sequence; print cart state after each step ---
print()

print("Step 1 → Add 'Paneer Tikka' ×2")
add_to_cart("Paneer Tikka", 2)
print("  Cart state:"); print_cart_state()

print("\nStep 2 → Add 'Gulab Jamun' ×1")
add_to_cart("Gulab Jamun", 1)
print("  Cart state:"); print_cart_state()

print("\nStep 3 → Add 'Paneer Tikka' ×1  (quantity should update to 3)")
add_to_cart("Paneer Tikka", 1)
print("  Cart state:"); print_cart_state()

print("\nStep 4 → Try to add 'Mystery Burger'  (does not exist in menu)")
add_to_cart("Mystery Burger")
print("  Cart state:"); print_cart_state()

print("\nStep 5 → Try to add 'Chicken Wings'  (exists but is unavailable)")
add_to_cart("Chicken Wings")
print("  Cart state:"); print_cart_state()

print("\nStep 6 → Remove 'Gulab Jamun'")
remove_from_cart("Gulab Jamun")
print("  Cart state:"); print_cart_state()

# Final Order Summary
print_order_summary()


# ============================================================
# TASK 3 — Inventory Tracker with Deep Copy  (6 marks)
# ============================================================

print("\n" + "=" * 60)
print("  TASK 3 — Inventory Tracker with Deep Copy")
print("=" * 60)

# Step 1: Deep copy inventory BEFORE making any changes
# import copy was done at the top of the file
inventory_backup = copy.deepcopy(inventory)

# --- Demonstrate that the deep copy is truly independent ---
print("\n--- Deep Copy Demonstration ---")
inventory["Paneer Tikka"]["stock"] = 999            # deliberate temporary change
print(f"  inventory['Paneer Tikka']['stock']        = "
      f"{inventory['Paneer Tikka']['stock']}   ← manually changed")
print(f"  inventory_backup['Paneer Tikka']['stock'] = "
      f"{inventory_backup['Paneer Tikka']['stock']}   ← backup unaffected ✓")

# Restore inventory to its original state before continuing
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]
print(f"  Restored to original stock: {inventory['Paneer Tikka']['stock']}")

# Step 2: Deduct cart quantities from inventory (order fulfilment)
print("\n--- Order Fulfilment: Deducting cart items from inventory ---")
for entry in cart:
    item = entry["item"]
    qty  = entry["quantity"]
    if item in inventory:
        available_stock = inventory[item]["stock"]
        if available_stock >= qty:
            inventory[item]["stock"] -= qty
            print(f"  ✓ '{item}': deducted {qty}.  "
                  f"Stock remaining: {inventory[item]['stock']}")
        else:
            # Insufficient stock — deduct only what is available; never go below 0
            print(f"  ⚠ '{item}': only {available_stock} in stock (needed {qty}). "
                  f"Deducting all {available_stock}.")
            inventory[item]["stock"] = 0

# Step 3: Reorder Alerts for items at or below their reorder level
print("\n--- Reorder Alerts ---")
alerts_triggered = False
for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        alerts_triggered = True
        print(f"  ⚠ Reorder Alert: {item} — Only {details['stock']} unit(s) left "
              f"(reorder level: {details['reorder_level']})")
if not alerts_triggered:
    print("  ✓ No items currently require reordering.")

# Step 4: Print both dicts to confirm deep copy protected the original
print("\n--- Inventory vs Backup (proving deep copy worked) ---")
print(f"  {'Item':<18} {'Current Stock':>14} {'Backup Stock':>13}")
print("  " + "-" * 48)
for item in inventory:
    curr = inventory[item]["stock"]
    bkup = inventory_backup[item]["stock"]
    flag = "  ← changed" if curr != bkup else ""
    print(f"  {item:<18} {curr:>14} {bkup:>13}{flag}")


# ============================================================
# TASK 4 — Daily Sales Log Analysis  (6 marks)
# ============================================================

print("\n" + "=" * 60)
print("  TASK 4 — Daily Sales Log Analysis")
print("=" * 60)

# Step 1: Total revenue per day
print("\n--- Revenue Per Day ---")
daily_revenue = {}
for date, orders in sales_log.items():
    daily_revenue[date] = round(sum(order["total"] for order in orders), 2)
    print(f"  {date}:  ₹{daily_revenue[date]:.2f}")

# Step 2: Best-selling day (highest total revenue)
best_day = max(daily_revenue, key=daily_revenue.get)
print(f"\nBest-selling day  : {best_day}  (₹{daily_revenue[best_day]:.2f})")

# Step 3: Most ordered item across all individual orders
item_order_count = {}
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_order_count[item] = item_order_count.get(item, 0) + 1

most_ordered = max(item_order_count, key=item_order_count.get)
print(f"Most ordered item : {most_ordered}  "
      f"(appeared in {item_order_count[most_ordered]} orders)")

# Step 4: Add new day and reprint updated table + best-selling day
sales_log["2025-01-05"] = [
    {"order_id": 11,
     "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12,
     "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

print("\n--- Updated Revenue Per Day (after adding 2025-01-05) ---")
daily_revenue_updated = {}
for date, orders in sales_log.items():
    daily_revenue_updated[date] = round(sum(o["total"] for o in orders), 2)
    print(f"  {date}:  ₹{daily_revenue_updated[date]:.2f}")

best_day_updated = max(daily_revenue_updated, key=daily_revenue_updated.get)
print(f"\nUpdated Best-selling day : {best_day_updated}  "
      f"(₹{daily_revenue_updated[best_day_updated]:.2f})")

# Step 5: Using enumerate, print a numbered list of ALL orders across ALL dates
print("\n--- All Orders — Numbered with enumerate() ---")

# Flatten all (date, order) pairs into a single iterable
all_orders = [
    (date, order)
    for date, orders in sales_log.items()
    for order in orders
]

for num, (date, order) in enumerate(all_orders, start=1):
    items_str = ", ".join(order["items"])
    print(f"  {num:>2}. [{date}] Order #{order['order_id']:<3} "
          f"— ₹{order['total']:.2f} — Items: {items_str}")
