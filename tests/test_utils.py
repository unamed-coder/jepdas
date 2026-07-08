import datetime
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

import pytest

from backend.services.utils import *


@pytest.fixture
def sample_fee():
    yield Fee(
        "Sample fee",
        datetime.date(1970, 1, 1),
        datetime.date(1980, 1, 1),
        Quantity(0, "pieces", "x"),
        Quantity(100, "pieces", "x"),
        Quantity(1.5, "pieces", "x"),
    )


class TestQuantity:
    def test_add(self):
        a = Quantity(1.2, "metre", "m")
        b = Quantity(2.3, "metre", "m")
        c = a + b

        assert c.unit == "metre"
        assert c.unit_alias == "m"
        assert c.value == a.value + b.value

    def test_sub(self):
        a = Quantity(1.2, "metre", "m")
        b = Quantity(2.3, "metre", "m")
        c = b - a

        assert c.unit == "metre"
        assert c.unit_alias == "m"
        assert c.value == b.value - a.value

    def test_pos(self):
        val = Quantity(15, "litre", "L")
        pval = +val

        assert pval.unit == val.unit
        assert pval.unit_alias == val.unit_alias
        assert pval.value == val.value

    def test_neg(self):
        val = Quantity(15, "litre", "L")
        nval = -val

        assert nval.unit == val.unit
        assert nval.unit_alias == val.unit_alias
        assert nval.value == -val.value

    def test_repl(self):
        val = Quantity(9.8, "metres per square second", "m/s\u00b2")
        rval = str(val)

        assert isinstance(rval, str)
        assert rval == f"{val.value}{val.unit_alias}"
