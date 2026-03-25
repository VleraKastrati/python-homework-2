# 3. Custom Validation Exception


class InvalidQuantityError(Exception):
    pass


def check_quantity(quantity):
    if quantity <= 0 or quantity > 1000:
        raise InvalidQuantityError("Quantity must be between 1 and 1000")
    return "Valid quantity"


try:
    print(check_quantity(50))
except InvalidQuantityError as e:
    print(e)
