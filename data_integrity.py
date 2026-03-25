# 7. Data Integrity Check

orders = [
    {"order_id": 1, "product": "Book", "price": 20},
    {"order_id": 2, "product": "", "price": 15},
    {"order_id": 3, "product": "Pen", "price": -5},
    {"order_id": None, "product": "Notebook", "price": 25}
]


def validate_orders(order_list):
    invalid_orders = []

    for order in order_list:
        errors = []

        if order["order_id"] is None:
            errors.append("order_id is None")

        if not order["product"]:
            errors.append("product is empty")

        if order["price"] <= 0:
            errors.append("price is not positive")

        if errors:
            invalid_orders.append({
                "order": order,
                "errors": errors
            })

    return invalid_orders


result = validate_orders(orders)

for item in result:
    print(item)