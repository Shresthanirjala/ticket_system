# Sydney Zoo Ticket Management System



def main():

    # Ticket price database where it stores all availale ticket types and its price.
  

    TICKET_PRICES = {
        "Adult": 45,
        "Child": 25,
        "Family Pass": 120
    }

    # list which stores all users order.

    ticket_orders = []

    while True:

        
      # Displaying options and take user inputs.

        print("\n--- Sydney Zoo Ticket Management System ---")
        print("1. Add Ticket Order")
        print("2. View Orders")
        print("3. Calculate Total Cost")
        print("4. Exit Program")

        choice = input("Select an option (1-4): ")

        
          #if the choice is 1 it displays available tickets  and their prices.
        if choice == '1':

            print("\nAvailable Tickets:")
            print("- Adult: $45")
            print("- Child: $25")
            print("- Family Pass: $120 (Includes 2 Adults + 2 Children)")

            # Get and normalize ticket type input
            selected_type = input("Enter Ticket Type: ").title()

            # if selected ticket type is not availale throws an error saying invalid ticket type.
            if selected_type not in TICKET_PRICES:
                print("Error: Invalid ticket type.")
                continue

          
            try:
                quantity = int(input(f"Enter quantity for {selected_type}: ")) # takes user input for quantity.
                if quantity <= 0:
                    print("Error: Quantity must be greater than zero.") #if quantity is less than 0 or equals to 0 throws a error message
                    continue
            except ValueError:
                print("Error: Please enter a valid number.") # if user selects non integer value again throws an error.
                continue

            # adds the order to the list as a dictionary
            ticket_orders.append({
                "type": selected_type,
                "quantity": quantity,
                "price": TICKET_PRICES[selected_type]
            })

            print(f"Success: Added {quantity} x {selected_type}") # prints the added success message.

     

        elif choice == '2':

            if not ticket_orders:
                print("No ticket orders found.") # if user selects option 2 and if there's not any order it throws a message .
                continue

            # if theres order it displays with ticket type, quantity unit price and subtotal.
            print(f"\n{'Type':<15} {'Qty':<10} {'Unit Price':<15} {'Subtotal':<10}")
            print("-" * 50)

     
            # loop which go through all the orders stored in the ticket_orders list and calculates subtotal for each order and displays it.
            for order in ticket_orders:
                subtotal = order['quantity'] * order['price']
                print(f"{order['type']:<15} {order['quantity']:<10} ${order['price']:<14.2f} ${subtotal:<10.2f}")

      
        elif choice == '3':

            if not ticket_orders: # if there's no order it throws a message saying no orders to calculate.
                print("No orders to calculate.")
                continue


            # # Calculate the total cost of all ticket orders
            total = sum(o['quantity'] * o['price'] for o in ticket_orders)

            # if total cost is greater than 200 it applies 10% discount and stores the discounted amount in the variable 'discount'. If total is less than 200 discount remains 0.
            discount = 0
            if total >= 200:
                discount = total * 0.10

            # in the final amount it subtracts the  total amount with the discount amount and stores in variable name final.
            final = total - discount

            # Display billing summary
            print(f"\nSubtotal:       ${total:>8.2f}") # displays the total amount without discount.
            print(f"Discount:       -${discount:>7.2f}") # displays the discounted amount if any. If no discount applied it shows 0.00.
            print("-" * 30) 
            print(f"Final Total:    ${final:>8.2f}") # displays the final amount after the discount.

        # Ends the program safely and breaks the loop.

        elif choice == '4':
            print("Thank You!! Have a great day at Sydney Zoo!")
            break

        # This block runs when the user enters a menu option that is not 1, 2, 3, or 4.
       
        else:
            print("Invalid selection. Choose 1-4.")


# runs the program

if __name__ == "__main__":
    main()