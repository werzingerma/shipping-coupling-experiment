"""Black-box contract. The same oracle runs on each branch and in the omission trials."""

from importlib import import_module
from pathlib import Path

import pytest

from tests.oracle import samples

SCENARIO = Path(__file__).with_name("scenario.txt").read_text().strip()


@pytest.mark.parametrize("design", "abc")
@pytest.mark.parametrize("args,want", list(samples(SCENARIO)))
def test_quote(design, args, want):
    quote = import_module(f"shipping.{design}").quote
    assert quote(*args) == want
