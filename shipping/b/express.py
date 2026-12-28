LABELS = {"shop": "Expressversand", "counter": "EXP"}


def quote(channel, subtotal):
    base = 890
    return base, LABELS[channel]
