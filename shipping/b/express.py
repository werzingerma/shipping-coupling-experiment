LABELS = {"shop": "Expressversand", "counter": "EXP"}


def quote(channel, subtotal):
    base = 990
    return base + 100, LABELS[channel]
