def quote(method, subtotal):
    if method == "standard":
        return (0 if subtotal >= 5000 else 490) + 100, "STD"
    if method == "express":
        return 990 + 100, "EXP"
    if method == "pickup":
        return 0, "ABH"
    raise KeyError(method)
