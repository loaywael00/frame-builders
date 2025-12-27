def book_snacks():
    items = [
        ("Popcorn Small", 80),
        ("Popcorn Large", 110),
        ("Nachos", 95),
        ("Fries", 50),
        ("Hot Dog", 85),
        ("Burger", 120),
        ("Pizza Slice", 90),
        ("Pepsi", 40),
        ("Red bull", 90),
        ("Water", 25),
        ("Chocolate", 35),
        ("Ice Cream", 45)
    ]
    print("_snacks list_")
    for i in range(len(items)):
        name, price = items[i]
        print(f"{i+1}_{name}_{price} LE")
    print("0_finish and print receipt")
    cart={}
    while True:
        pick_item=int(input('enter item num:__(0 to finish)'))
        if pick_item == 0:
            break
        elif pick_item >= 1 and pick_item <= len(items):
            index = pick_item - 1
            item_name, item_price = items[index]
            quantity_text = int(input(f"Enter quantity for {item_name}: "))
            if quantity_text > 0:
                # to add items on cart
                cart[item_name] = cart.get(item_name, 0) + quantity_text
                print(f"Added {quantity_text} x {item_name}.")
            else:
                print("Quantity must be greater than 0")
        else:
            print("sorry, out of the range")
    print("\n_Receipt_")
    if len(cart) == 0:
        print("No items selected.")
        print("Total: 0 LE")
        return 0
    total = 0
    for i in range(len(items)):
        name, price = items[i]
        if name in cart:
            quantity_text = cart[name]
            line_total = price * quantity_text
            total += line_total
            print(f"- {name}: {quantity_text} x {price} = {line_total} LE")

    print(f"\nTotal: {total} LE")
    return total



if __name__ == "__main__":
    book_snacks()