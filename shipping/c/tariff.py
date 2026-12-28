def fee(method, subtotal):
    if method == "standard":
        return 0 if subtotal >= 5000 else 490
    if method == "express":
        return 990
    if method == "pickup":
        return 0
    if method == "bike":
        return 690
    raise KeyError(method)
