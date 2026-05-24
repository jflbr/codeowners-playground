"""Billing service."""


def calculate_total(items: list[dict]) -> float:
    """Compute total."""
    return sum(item["price"] * item["quantity"] for item in items)
