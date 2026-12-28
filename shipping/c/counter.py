from .tariff import fee

LABELS = {
    "standard": "STD",
    "express": "EXP",
    "pickup": "ABH",
    "bike": "RAD",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
