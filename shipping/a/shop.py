def quote(method, subtotal):
    if method == "standard":
        return (0 if subtotal >= 5000 else 490), "Standardversand"
    if method == "express":
        return 990, "Expressversand"
    if method == "pickup":
        return 0, "Abholung"
    raise KeyError(method)
