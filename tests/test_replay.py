import pytest

from analysis.replay import REVISIONS, edges, read_tree, trial


@pytest.mark.parametrize("design,expected", [("a", 2), ("b", 3), ("c", 4)])
def test_dependency_count(design, expected):
    files = {
        p: v
        for p, v in read_tree(REVISIONS["base"]).items()
        if p.startswith(f"shipping/{design}/")
    }
    assert len(edges(files)) == expected


def test_missing_fee_change():
    baseline = read_tree(REVISIONS["base"])
    changed = read_tree(REVISIONS["E01"])
    for design, missing in [("a", "counter"), ("b", "standard"), ("c", "tariff")]:
        files = {p: v for p, v in changed.items() if p.startswith(f"shipping/{design}/")}
        path = f"shipping/{design}/{missing}.py"
        files[path] = baseline[path]
        result = trial(files, "E01")
        assert not result["import_error"]
        assert len(result["split_prices"]) == (4 if design == "a" else 0)
        assert len(result["errors"]) == (4 if design == "a" else 8)
        if design == "a":
            assert {"method": "standard", "total": 5500, "shop": 490, "counter": 0} in result[
                "split_prices"
            ]


def test_missing_module():
    files = {
        p: v
        for p, v in read_tree(REVISIONS["E04"]).items()
        if p.startswith("shipping/b/") and not p.endswith("bike.py")
    }
    assert trial(files, "E04")["import_error"]
