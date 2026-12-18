"""
College Canteen Order Queue
Course 1.1 - Programming Fundamentals
Unit II - Data Structures
"""

from queue import (
    add_order,
    complete_first_order,
    display_remaining_orders
)

def get_order_count():

    while True:
        try:
            count = int(input("Enter number of orders: "))

            if count < 0:
                print("Please enter zero or a positive number.")
            else:
                return count

        except ValueError:
            print("Invalid input. Please enter a whole number.")

def main():

    print("*" * 45)
    print("       COLLEGE CANTEEN ORDER QUEUE")
    print("*" * 45)

    # Create an empty queue
    order_queue = []

    # Get the number of orders
    number_of_orders = get_order_count()

    # Accept food orders from the user
    for position in range(1, number_of_orders + 1):

        while True:
            food_order = input(
                f"Enter order {position}: "
            ).strip()

            if food_order:
                add_order(order_queue, food_order)
                break

            print("Order cannot be empty. Enter a food item.")

    print("\nOrders received successfully!")

    # Complete the first order
    completed_order = complete_first_order(order_queue)

    if completed_order is None:
        print("\nThere are no orders to complete.")
    else:
        print(f"\nCompleted Order: {completed_order}")

    # Display remaining orders
    display_remaining_orders(order_queue)

    print("\nThank you for using the canteen order queue!")

if __name__ == "__main__":
    main()
