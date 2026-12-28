from . import express, pickup, standard

METHODS = {
    "standard": standard.quote,
    "express": express.quote,
    "pickup": pickup.quote,
}


def quote(channel, method, subtotal):
    return METHODS[method](channel, subtotal)
