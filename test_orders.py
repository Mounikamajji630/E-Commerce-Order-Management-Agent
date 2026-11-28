
from order_tools import (
    get_order_details,
    cancel_order,
    request_refund
)

print("\n===== TEST 1: TRACK ORDER =====")
print(get_order_details(1001))

print("\n===== TEST 2: CANCEL ORDER =====")
print(cancel_order(1002))

print("\n===== TEST 3: REQUEST REFUND =====")
print(request_refund(1003))
