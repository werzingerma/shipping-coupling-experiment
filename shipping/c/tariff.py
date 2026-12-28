def fee(method, subtotal):
    if method == "standard":
        return (0 if subtotal >= 5000 else 490) + 100
    if method == "express":
        return 990 + 100
    if method == "pickup":
        return 0
    raise KeyError(method)
