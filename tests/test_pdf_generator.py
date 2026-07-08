import datetime
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

import pytest

from backend.services.pdf_generator import PDFGenerator
from backend.services.utils import Fee, Client, Quantity

MEDIUM_SIZED_RESTAURANT = Client(
    "A medium-sized restaurant",
    "A501",
    [
        Fee(
            "Water bill",
            datetime.date(2026, 5, 14),
            datetime.date(2026, 6, 14),
            Quantity(150, "t"),  # reading_diff = 230
            Quantity(380, "t"),
            Quantity(6, "CNY"),
        )
    ],
)

SMALL_SIZED_INTERNET_BAR = Client(
    "A small-sized internet bar",
    "A407",
    [
        Fee(
            "Water bill",
            datetime.date(2026, 5, 1),
            datetime.date(2025, 6, 1),
            Quantity(156, "m\u00b3"),  # reading_diff = 15m³
            Quantity(171, "m\u00b3"),
            Quantity(4.19, "CNY"),  # current_amount = 62.85CNY
        ),
        Fee(
            "Electricity bill",
            datetime.date(2026, 5, 1),
            datetime.date(2025, 6, 1),
            Quantity(13605, "kW·h"),  # reading_diff = 9912kW·h
            Quantity(23517, "kW·h"),
            Quantity(0.93, "CNY"),  # current_amount = 9218.16CNY
        ),
    ],
)

LARGE_SCALE_SUPERMARKET = Client(
    "A large-scale supermarket",
    "B302",
    [
        Fee(
            "Electricity bill",
            datetime.date(2027, 3, 3),
            datetime.date(2027, 4, 1),
            Quantity(1288347.1, "kilowatt-hour", "kW·h"),  # reading_diff = 431430.2kW·h
            Quantity(1719777.3, "kilowatt-hour", "kW·h"),
            Quantity(1.0, unit_alias="CNY/kW·h"),  # current_amount = 431430.2CNY
        ),
        Fee(
            "Water bill",
            datetime.date(2027, 3, 3),
            datetime.date(2027, 4, 1),
            Quantity(3909, "cubic metre", "m\u00b3"),  # reading_diff = 1001.45
            Quantity(4910.45, "cubic metre", "m\u00b3"),
            Quantity(4, unit_alias="CNY/m\u00b3"),  # current_amount = 19641.8
        ),
        Fee(
            "Gas bill",
            datetime.date(2027, 3, 3),
            datetime.date(2027, 4, 1),
            Quantity(1834.91, "cubic metre", "m\u00b3"),  # reading_diff = 515
            Quantity(2349.91, "cubic metre", "m\u00b3"),
            Quantity(5, unit_alias="￥/m\u00b3"),  # current_amount = 2575
        ),
    ],
)


class TestPDFGenerator:
    @pytest.mark.parametrize(
        "client,expected_len",
        [
            pytest.param(MEDIUM_SIZED_RESTAURANT, 1),
            pytest.param(SMALL_SIZED_INTERNET_BAR, 2),
            pytest.param(LARGE_SCALE_SUPERMARKET, 3),
        ],
    )
    def test_fees_to_list(self, client, expected_len):
        gen = PDFGenerator()
        fees_list = gen._fees_to_list(client)

        assert isinstance(fees_list, list)
        assert len(fees_list) == expected_len

    @pytest.mark.parametrize(
        "client",
        [
            pytest.param(MEDIUM_SIZED_RESTAURANT),
            pytest.param(SMALL_SIZED_INTERNET_BAR),
            pytest.param(LARGE_SCALE_SUPERMARKET),
        ],
    )
    def test_output(self, client):
        output_dir = (BASE_DIR / "tests" / "files" / client.unit_number).with_suffix(
            ".pdf"
        )

        gen = PDFGenerator()
        gen.add_client(client)
        gen.output(output_dir)

        assert output_dir.exists
