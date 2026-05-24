"""Billing service."""


def calculate_total(items: list[dict]) -> float:
    return sum(item["price"] * item["quantity"] for item in items)


def apply_discount(total: float, percent: float) -> float:
    return total * (1 - percent / 100)
