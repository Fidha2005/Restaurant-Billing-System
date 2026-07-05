customer_name = input("Enter Customer Name: ")
print("=" * 40)
print("      WELCOME TO FOOD CORNER")
print("=" * 40)
print("\nMENU")
print("1. Burger      - ₹120")
print("2. Pizza       - ₹250")
print("3. Fries       - ₹80")
print("4. Coke        - ₹40")
print("5. Sandwich    - ₹150")
print("6. Exit")
total = 0
bill = ""

while True:

    choice = int(input("\nEnter your choice: "))

    if choice == 6:
        break

    quantity = int(input("Enter quantity: "))

    if choice == 1:
        total = total + (120 * quantity)
        bill = bill + f"Burger x{quantity} = ₹{120 * quantity}\n"
    elif choice == 2:
        total = total + (250 * quantity)
        bill = bill + f"Pizza x{quantity} = ₹{250 * quantity}\n"
    elif choice == 3:
        total = total + (80 * quantity)
        bill = bill + f"Fries x{quantity} = ₹{80 * quantity}\n"
    elif choice == 4:
        total = total + (40 * quantity)
        bill = bill + f"Coke x{quantity} = ₹{40 * quantity}\n"
    elif choice == 5:
        total = total + (150 * quantity)
        bill = bill + f"Sandwich x{quantity} = ₹{150 * quantity}\n"
    else:
        print("Invalid choice!")
print("\nSelect Payment Method")
print("1. Cash")
print("2. Card")
print("3. UPI")

payment = int(input("Enter your choice: "))

if payment == 1:
    payment_method = "Cash"
elif payment == 2:
    payment_method = "Card"
elif payment == 3:
    payment_method = "UPI"
else:
    payment_method = "Unknown"
discount = 0

if total >= 1000:
    discount = total * 0.10

total = total - discount
gst = total * 0.05
grand_total = total + gst

print("\n" + "=" * 40)
print("        FOOD CORNER BILL")
print("=" * 40)
print("Customer Name :", customer_name)
print("-" * 40)

print(bill)

print("-" * 40)
print("Subtotal      : ₹", total + discount)
print("Discount      : ₹", discount)
print("Subtotal After Discount : ₹", total)
print("GST (5%)      : ₹", gst)
print("Grand Total   : ₹", grand_total)
print("Payment Mode  :", payment_method)
print("-" * 40)
print("Thank You! Visit Again 😊")