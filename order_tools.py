
import json

ORDERS_FILE = "orders.json"


def load_orders():
    with open(ORDERS_FILE, "r") as file:
        return json.load(file)


def save_orders(orders):
    with open(ORDERS_FILE, "w") as file:
        json.dump(orders, file, indent=4)


# Tool 1: Track Order
def get_order_details(order_id):
    orders = load_orders()

    order = orders.get(str(order_id))

    if order:
        return {
            "order_id": order_id,
            **order
        }

    return {"error": "Order not found"}


# Tool 2: Cancel Order
def cancel_order(order_id):
    orders = load_orders()
    order = orders.get(str(order_id))

    if not order:
        return {"error": "Order not found"}

    if order["status"] != "Processing":
        return {
            "message": "Order cannot be cancelled",
            "current_status": order["status"]
        }

    order["status"] = "Cancelled"
    order["expected_delivery"] = None
    order["refund_status"] = "Refund Pending"

    save_orders(orders)

    return {
        "message": "Order cancelled successfully",
        "order_id": order_id,
        "refund_status": order["refund_status"]
    }


# Tool 3: Request Refund
def request_refund(order_id):
    orders = load_orders()
    order = orders.get(str(order_id))

    if not order:
        return {"error": "Order not found"}

    if order["status"] != "Delivered":
        return {
            "error": "Refund request is allowed only for delivered orders"
        }

    if order["refund_status"] != "Not Requested":
        return {
            "message": "Refund already requested or processed",
            "refund_status": order["refund_status"]
        }

    order["refund_status"] = "Requested"

    save_orders(orders)

    return {
        "message": "Refund request submitted successfully",
        "order_id": order_id,
        "refund_amount": order["amount"],
        "refund_status": order["refund_status"]
    }
