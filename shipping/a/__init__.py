from . import counter, shop

CHANNELS = {"shop": shop.quote, "counter": counter.quote}


def quote(channel, method, subtotal):
    return CHANNELS[channel](method, subtotal)
