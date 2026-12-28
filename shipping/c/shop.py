from .tariff import fee

LABELS = {
    "standard": "In 3 bis 5 Tagen",
    "express": "Am nächsten Werktag",
    "pickup": "Im Laden abholen",
}


def quote(method, subtotal):
    return fee(method, subtotal), LABELS[method]
