
def calculate_total(price: float, quantity: int) -> float:
    """Calculate the total cost of purchasing multiple units."""

    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ValueError("Price must be a number.")

    if price < 0:
        raise ValueError("Price cannot be negative.")

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be a whole number.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return price * quantity
