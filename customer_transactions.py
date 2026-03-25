# 1. Customer Transactions

transactions = [
    {"customer_id": 1, "amount": 80, "status": "success"},
    {"customer_id": 2, "amount": -10, "status": "success"},
    {"customer_id": 3, "amount": 120, "status": "failed"},
    {"customer_id": 4, "amount": 60, "status": "success"}
]


def valid_transactions(transactions):
    valid = []

    for t in transactions:
        if t["amount"] > 0:
            if t["status"] == "success":
                valid.append(t)

    return valid


valid = valid_transactions(transactions)
print(valid)


