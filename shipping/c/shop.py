from .tariff import fee

LABELS = {
    "standard": "Standardversand",
    "express": "Expressversand",
    "pickup": "Abholung",
    "bike": "Fahrradkurier",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
