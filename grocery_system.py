
# Online Grocery Ordering System

products = {
    "1": ("Rice", 2.000),
    "2": ("Milk", 1.500),
    "3": ("Bread", 1.000),
    "4": ("Eggs", 2.500),
    "5": ("Sugar", 1.200)
}

total = 0.0

print("================================")
print("   ONLINE GROCERY ORDERING SYSTEM")
print("================================")

print("\nAvailable Products:")

for number, product in products.items():
    print(number, "-", product[0], "-", product[1], "OMR")

print("\nEnter 0 to finish your order.")

while True:
    choice = input("\nEnter product number: ")

    if choice == "0":
        break

    if choice in products:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            product_name, price = products[choice]
            cost = price * quantity
            total += cost

            print(product_name, "added successfully.")
            print("Item cost:", round(cost, 3), "OMR")
        else:
            print("Invalid quantity. Please enter a positive number.")

    else:
        print("Invalid product number. Please try again.")

discount = 0.0

if total >= 10:
    discount = total * 0.10
    print("\nYou received a 10% discount!")

final_total = total - discount

print("\n========== ORDER SUMMARY ==========")
print("Subtotal:", round(total, 3), "OMR")
print("Discount:", round(discount, 3), "OMR")
print("Final Total:", round(final_total, 3), "OMR")
print("Thank you for shopping with us!")

