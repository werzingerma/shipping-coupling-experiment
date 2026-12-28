LABELS = {"shop": "In 3 bis 5 Tagen", "counter": "STD"}


def quote(channel, subtotal):
    base = 0 if subtotal >= 5000 else 490
    return base, LABELS[channel]
