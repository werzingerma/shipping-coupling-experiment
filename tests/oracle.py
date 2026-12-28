"""Price vectors in cents, independent of production formulas."""

TOTALS = (0, 4999, 5000, 5001, 5500, 5999, 6000, 6001, 20000)
BASE = (490, 490, 0, 0, 0, 0, 0, 0, 0)
STANDARD = {
    "E01": (490, 490, 490, 490, 490, 490, 0, 0, 0),
    "E06": (590, 590, 100, 100, 100, 100, 100, 100, 100),
}
EXPRESS = {"E02": 890, "E05": 1290, "E06": 1090}


def samples(case):
    assert case in {"base", "E01", "E02", "E03", "E04", "E05", "E06"}
    shop = ["Standardversand", "Expressversand", "Abholung"]
    counter = ["STD", "EXP", "ABH"]
    methods = ["standard", "express", "pickup"]
    if case == "E03":
        shop = ["In 3 bis 5 Tagen", "Am nächsten Werktag", "Im Laden abholen"]
    if case == "E04":
        methods.append("bike")
        shop.append("Fahrradkurier")
        counter.append("RAD")
    if case == "E05":
        shop[1], counter[1] = "Morgen bis 12 Uhr", "E12"
    for channel, labels in [("shop", shop), ("counter", counter)]:
        for i, total in enumerate(TOTALS):
            prices = [STANDARD.get(case, BASE)[i], EXPRESS.get(case, 990), 0, 690]
            for j, method in enumerate(methods):
                yield (channel, method, total), (prices[j], labels[j])
