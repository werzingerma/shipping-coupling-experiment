LABELS = {"shop": "Am nächsten Werktag", "counter": "EXP"}


def quote(channel, subtotal):
    base = 990
    return base, LABELS[channel]
