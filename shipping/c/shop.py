from .tariff import fee

LABELS = {
    "standard": "Standardversand",
    "express": "Expressversand",
    "pickup": "Abholung",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
