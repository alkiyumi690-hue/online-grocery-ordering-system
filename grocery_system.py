
# Online Grocery Ordering System - Version 2

products = {
    1: ["Rice", 2.000],
    2: ["Milk", 1.500],
    3: ["Bread", 1.000],
    4: ["Eggs", 2.500],
    5: ["Sugar", 1.200]
}

total = 0.0

print("ONLINE GROCERY ORDERING SYSTEM")
print("--------------------------------")

for number, item in products.items():
    print(number, item[0], "-", item[1], "OMR")

while True:
    try:
        choice = int(input("\nEnter product number (0 to finish): "))
    except ValueError:
        print("Please enter numbers only!")
        continue

    if choice == 0:
        break

    elif choice in products:
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter numbers only!")
            continue

        if quantity > 0:
            price = products[choice][1]
            cost = price * quantity
            total = total + cost

            print("Product:", products[choice][0])
            print("Cost:", round(cost, 3), "OMR")
        else:
            print("Invalid quantity!")

    else:
        print("Invalid product number!")

if total >= 10:
    discount = total * 0.10
else:
    discount = 0

final_total = total - discount

print("\n========== RECEIPT ==========")
print("Subtotal:", round(total, 3), "OMR")
print("Discount:", round(discount, 3), "OMR")
print("Final Total:", round(final_total, 3), "OMR")
print("Thank you for shopping!")
