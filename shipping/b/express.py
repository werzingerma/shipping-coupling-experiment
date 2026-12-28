LABELS = {"shop": "Morgen bis 12 Uhr", "counter": "E12"}


def quote(channel, subtotal):
    base = 1290
    return base, LABELS[channel]
