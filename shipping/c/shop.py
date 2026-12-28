from .tariff import fee

LABELS = {
    "standard": "Standardversand",
    "express": "Morgen bis 12 Uhr",
    "pickup": "Abholung",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
