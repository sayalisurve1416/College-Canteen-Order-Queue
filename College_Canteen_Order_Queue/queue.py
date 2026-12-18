
"""
Queue operations for College Canteen Order Queue.
Queue follows FIFO: First In, First Out.
"""

def add_order(order_queue, food_order):
    """Add a food order at the end of the queue."""
    order_queue.append(food_order)


def complete_first_order(order_queue):
    """Complete the first order."""
    if len(order_queue) == 0:
        return None
    
    return order_queue.pop(0)


def display_remaining_orders(order_queue):
    """Display all remaining orders."""

    if len(order_queue) == 0:
        print("No remaining orders.")
        return

    print("\nRemaining Orders:")

    for position, order in enumerate(order_queue, start=1):
        print(f"{position}. {order}")

    print(f"Total Remaining Orders: {len(order_queue)}")
