# Sydney Zoo Ticket Management System


def main():

    # Store ticket types and their prices
    TICKET_PRICES = {
        "Adult": 45,
        "Child": 25,
        "Family Pass": 120
    }

    # List to store all ticket orders
    ticket_orders = []

    while True:

        # Main Menu
        print("\n--- Sydney Zoo Ticket Management System ---")
        print("1. Add Ticket Order")
        print("2. View Orders")
        print("3. Calculate Total Cost")
        print("4. Exit Program")

        choice = input("Select an option (1-4): ")

        # Add Ticket Order
        if choice == '1':

            # Show available ticket types
            print("\nAvailable Tickets:")
            print("- Adult: $45")
            print("- Child: $25")
            print("- Family Pass: $120 (Includes 2 Adults + 2 Children)")

            # Get user input for ticket type
            selected_type = input("Enter Ticket Type: ").title()

            # Validate ticket type
            if selected_type not in TICKET_PRICES:
                print("Error: Invalid ticket type.")
                continue

            # Get and validate quantity
            try:
                quantity = int(input(f"Enter quantity for {selected_type}: "))
                if quantity <= 0:
                    print("Error: Quantity must be greater than zero.")
                    continue
            except ValueError:
                print("Error: Please enter a valid number.")
                continue

            # Store order in list
            ticket_orders.append({
                "type": selected_type,
                "quantity": quantity,
                "price": TICKET_PRICES[selected_type]
            })

            print(f"Success: Added {quantity} x {selected_type}")

        # View Orders
        elif choice == '2':

            # If no orders exist
            if not ticket_orders:
                print("No ticket orders found.")
                continue

            # Display table header
            print(f"\n{'Type':<15} {'Qty':<10} {'Unit Price':<15} {'Subtotal':<10}")
            print("-" * 50)

            # Display each order
            for order in ticket_orders:
                subtotal = order['quantity'] * order['price']
                print(f"{order['type']:<15} {order['quantity']:<10} ${order['price']:<14.2f} ${subtotal:<10.2f}")

        # Total Cost Calculate
        elif choice == '3':

            # If no orders exist
            if not ticket_orders:
                print("No orders to calculate.")
                continue

            # Calculating total cost of all tickets
            total = sum(o['quantity'] * o['price'] for o in ticket_orders)

            # Calculating discount amount if total cost is $200 or more
            discount = 0
            if total >= 200:
                discount = total * 0.10

            # Final amount 
            final = total - discount

            # Display summary
            print(f"\nSubtotal:       ${total:>8.2f}")
            print(f"Discount:       -${discount:>7.2f}")
            print("-" * 30)
            print(f"Final Total:    ${final:>8.2f}")

        # Exit 
        elif choice == '4':
            print("Thank You!! Have a great day at Sydney Zoo!")
            break

       
        else:
            print("Invalid selection. Choose 1-4")


# Run the program
if __name__ == "__main__":
    main()