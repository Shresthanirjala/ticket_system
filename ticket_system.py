# Sydney Zoo Ticket Management System



def main():

    # Ticket price database
    # This dictionary stores all available ticket types and their prices.
    # It is used for validation and cost calculation.

    TICKET_PRICES = {
        "Adult": 45,
        "Child": 25,
        "Family Pass": 120
    }

    # Ticket orders storage
    # This list stores all user orders.
    # Each order is stored as a dictionary:
    # {type, quantity, price}

    ticket_orders = []

    while True:

        # MAIN MENU SYSTEM
        # This loop keeps the program running until user exits.
        # It continuously displays options and takes user input.

        print("\n--- Sydney Zoo Ticket Management System ---")
        print("1. Add Ticket Order")
        print("2. View Orders")
        print("3. Calculate Total Cost")
        print("4. Exit Program")

        choice = input("Select an option (1-4): ")

        # OPTION 1: ADD TICKET ORDER
        # This section allows user to create a new ticket order.
        # It validates ticket type and quantity before saving.

        if choice == '1':

            print("\nAvailable Tickets:")
            print("- Adult: $45")
            print("- Child: $25")
            print("- Family Pass: $120 (Includes 2 Adults + 2 Children)")

            # Get and normalize ticket type input
            selected_type = input("Enter Ticket Type: ").title()

            # Validate ticket type exists in system
            # If ticket type is not found in the TICKET_PRICES dictionary an error message is shown and the user is returned to the menu.
            if selected_type not in TICKET_PRICES:
                print("Error: Invalid ticket type.")
                continue

            # Validate quantity input (must be positive integer)
            # This block takes user input for ticket quantity.
            # It checks that the input is valid and greater than zero.
            # If the input is not a number or is less than or equal to zero, an error is shown and the user is returned to the menu.
            # If valid the quantity is accepted and used for the order.
            try:
                quantity = int(input(f"Enter quantity for {selected_type}: "))
                if quantity <= 0:
                    print("Error: Quantity must be greater than zero.")
                    continue
            except ValueError:
                print("Error: Please enter a valid number.")
                continue

            # adds the order to the list as a dictionary
            ticket_orders.append({
                "type": selected_type,
                "quantity": quantity,
                "price": TICKET_PRICES[selected_type]
            })

            print(f"Success: Added {quantity} x {selected_type}")

        # OPTION 2: VIEW ORDERS
        # This section displays all stored ticket orders.
        # It shows a formatted table with subtotal calculations.

        elif choice == '2':

            if not ticket_orders:
                print("No ticket orders found.")
                continue

            # Print table header for readability
            print(f"\n{'Type':<15} {'Qty':<10} {'Unit Price':<15} {'Subtotal':<10}")
            print("-" * 50)

            # Loop through all orders and calculate subtotal per item
            # This loop goes through each dictionary item inside the ticket_orders list.
            # For every order it takes 'quantity' and 'price' values from that dictionary
            # and multiplies them to calculate subtotal (total cost for that single order).

            for order in ticket_orders:
                subtotal = order['quantity'] * order['price']
                print(f"{order['type']:<15} {order['quantity']:<10} ${order['price']:<14.2f} ${subtotal:<10.2f}")

        # OPTION 3: CALCULATE TOTAL COST
        # This section calculates total bill for all orders.
        # It also applies a 10% discount if total >= $200.

        elif choice == '3':

            if not ticket_orders:
                print("No orders to calculate.")
                continue

            # Calculate total cost of all orders
            # sum() goes through every order stored in the ticket_orders list.
            # For each order, it multiplies the quantity by the price to get that order's total cost.
            # It then adds all of these values together and stores the final amount in the variable 'total'.
            total = sum(o['quantity'] * o['price'] for o in ticket_orders)

            # if the total cost calculated is greater than or equal to $200 a discount of 10% is applied.
            discount = 0
            if total >= 200:
                discount = total * 0.10

            # Final payable amount after discount
            final = total - discount

            # Display billing summary
            print(f"\nSubtotal:       ${total:>8.2f}")
            print(f"Discount:       -${discount:>7.2f}")
            print("-" * 30)
            print(f"Final Total:    ${final:>8.2f}")

        # OPTION 4: EXIT PROGRAM
        # Ends the program safely and breaks the loop.

        elif choice == '4':
            print("Thank You!! Have a great day at Sydney Zoo!")
            break

        # This block runs when the user enters a menu option that is not 1, 2, 3, or 4.
        # It prevents the program from accepting wrong input and shows an error message
        # asking the user to choose a valid option from the menu.
        else:
            print("Invalid selection. Choose 1-4.")


# runs the program

if __name__ == "__main__":
    main()