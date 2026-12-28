from .tariff import fee

LABELS = {
    "standard": "STD",
    "express": "EXP",
    "pickup": "ABH",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
