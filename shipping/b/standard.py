LABELS = {"shop": "Standardversand", "counter": "STD"}


def quote(channel, subtotal):
    base = 0 if subtotal >= 5000 else 490
    return base + 100, LABELS[channel]
