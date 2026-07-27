orders = {}

def add_order(order_id, restaurant, items, total):
    orders.setdefault(order_id, {})
    orders[order_id]["restaurant"] = restaurant
    orders[order_id]["items"] = items
    orders[order_id]["total"] = total

def update_total(order_id, new_total):
    if order_id in orders:
        orders[order_id]["total"] = new_total
    else:
        print("Order not found.")

num_orders = int(input("Enter number of orders: "))

for i in range(num_orders):
    order_id = input("\nEnter Order ID: ")
    restaurant = input("Enter Restaurant Name: ")

    n = int(input("Enter number of items: "))
    items = []

    for j in range(n):
        items.append(input("Enter item: "))

    total = float(input("Enter Total Amount: "))

    add_order(order_id, restaurant, items, total)

print("\nCurrent Orders")
print(orders)

order = input("\nEnter Order ID to update total: ")
new_total = float(input("Enter new total: "))

update_total(order, new_total)

print("\nUpdated Orders")
print(orders)