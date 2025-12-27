def book_combos():
    combos = [
        ("Pepsi + Fries", 60, 90),        # بدل 90 _ 60
        ("2x Popcorn", 170, 200),         # بدل 200 _ 170
        ("Burger + Pepsi", 140, 160),     # بدل 160 _ 140
        ("Pizza Slice + Pepsi", 120, 130),# بدل 130 _ 120
        ("Hot Dog + Fries", 120, 135)     # بدل 135 _ 120
    ]
    print("_Cinema Combos Menu_")
    for i in range(len(combos)):
        name, discount_price, normal_price = combos[i]
        print(f"{i+1}_ {name} _ {discount_price} LE (instead of {normal_price} LE)")
    print("0_Finish and print receipt")
    cart = {}
    while True:
        combo_item=int(input('enter combo num:__(0 to finish)'))
        if combo_item == 0:
            break
        elif combo_item >= 1 and combo_item <= len(combos):
            index = combo_item - 1
            combo_name, discount_price, normal_price = combos[index]
            quantity_text = int(input(f"Enter quantity for {combo_name}: "))
            if quantity_text > 0:
                # to add combo on cart
                cart[combo_name] = cart.get(combo_name, 0) + quantity_text
                print(f"Added {quantity_text} x {combo_name}.")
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
    for i in range(len(combos)):
        name, discount_price, normal_price = combos[i]
        if name in cart:
            quantity_text = cart[name]
            line_total = discount_price * quantity_text
            total += line_total
            print(f"- {name}: {quantity_text} x {discount_price} = {line_total} LE")

    print(f"\nTotal: {total} LE")
    return total

if __name__ == "__main__":
    book_combos()