LABELS = {"shop": "Standardversand", "counter": "STD"}


def quote(channel, subtotal):
    base = 0 if subtotal >= 6000 else 490
    return base, LABELS[channel]
