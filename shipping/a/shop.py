def quote(method, subtotal):
    if method == "standard":
        return (0 if subtotal >= 5000 else 490), "In 3 bis 5 Tagen"
    if method == "express":
        return 990, "Am nächsten Werktag"
    if method == "pickup":
        return 0, "Im Laden abholen"
    raise KeyError(method)
