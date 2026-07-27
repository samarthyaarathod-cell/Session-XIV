cart = {}

num_users = int(input("Enter number of users: "))

for i in range(num_users):
    username = input("\nEnter username: ")

    cart[username] = {}

    num_items = int(input(f"Enter number of items for {username}: "))

    for j in range(num_items):
        item_id = input(f"\nEnter Item ID {j+1}: ")
        item_name = input("Enter Item Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        cart[username][item_id] = {
            "name": item_name,
            "quantity": quantity,
            "price": price
        }

print("\nFlipkart Shopping Cart")
for user, items in cart.items():
    print(f"\nUser: {user}")
    for item_id, details in items.items():
        print(item_id, ":", details)