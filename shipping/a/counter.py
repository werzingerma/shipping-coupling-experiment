def quote(method, subtotal):
    if method == "standard":
        return (0 if subtotal >= 5000 else 490), "STD"
    if method == "express":
        return 990, "EXP"
    if method == "pickup":
        return 0, "ABH"
    if method == "bike":
        return 690, "RAD"
    raise KeyError(method)
