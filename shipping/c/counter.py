from .tariff import fee

LABELS = {
    "standard": "STD",
    "express": "E12",
    "pickup": "ABH",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
