LABELS = {"shop": "Fahrradkurier", "counter": "RAD"}


def quote(channel, subtotal):
    base = 690
    return base, LABELS[channel]
