LABELS = {"shop": "Im Laden abholen", "counter": "ABH"}


def quote(channel, subtotal):
    base = 0
    return base, LABELS[channel]
