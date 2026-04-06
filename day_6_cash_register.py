convenience_store_items = ["Milk", "Bread", "Eggs", "Coffee", "Bottled Water", "Soda", "Chips", "Candy Bar"]

total = 0.0
products_purchased = " "

want_continue = input("Welcome to the convenience store. Do you want to buy something today(y/n)? ")

while want_continue.lower() == 'y':
    try:
        product_name = input("Product name: ")
        price = float(input(f"The product price for {product_name}: $"))
        total += price
        if products_purchased:
            products_purchased += ", " + product_name
        else:
            products_purchased = product_name
        want_continue = input("Do you want anything else? (y/n): ")
        print("-" * 20)

    except ValueError:
        print("Invalid value! Try again.")

print(f"The total value is: ${total:.2f}")
print(f"And you bought: {products_purchased}")
print("Thank you. We hope to see you again.")