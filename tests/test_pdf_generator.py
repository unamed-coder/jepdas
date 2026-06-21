import pytest

import datetime
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.pdf_generator import PDFGenerator
from backend.utils import Fee, Client, Quantity

CLIENT_CASE_1 = Client(
    "dummy",
    "Unit 1",
    [
        Fee(
            "真的费",
            datetime.date(2026, 5, 14),
            datetime.date(2026, 5, 16),
            Quantity(150, "t"),
            Quantity(160, "t"),
            Quantity(2, "CNY"),
        )
    ],
)

CLIENT_CASE_2 = Client(
    "dummy",
    "Unit 2",
    [
        Fee(
            "水费",
            datetime.date(2026, 5, 1),
            datetime.date(2025, 6, 1),
            Quantity(135, "m\u00b3"),
            Quantity(167, "m\u00b3"),
            Quantity(3, "元"),
        ),
        Fee(
            "电费",
            datetime.date(2026, 5, 1),
            datetime.date(2025, 6, 1),
            Quantity(14.53, "kW·h"),
            Quantity(104.39, "kW·h"),
            Quantity(0.3, "元"),
        ),
    ],
)

CLIENT_CASE_3 = Client(
    "dummy",
    "Unit 3",
    [
        Fee(
            "窝囊费",
            datetime.date(1921, 7, 23),
            datetime.date(1949, 10, 1),
            Quantity(114, "个", "PCS"),
            Quantity(514, "个", "PCS"),
            Quantity(67, "个", "PCS"),
        ),
        Fee(
            "样例费",
            datetime.date(1921, 7, 23),
            datetime.date(1949, 10, 1),
            Quantity(4.5, "个", "PCS"),
            Quantity(59, "个", "PCS"),
            Quantity(0.1, "个", "PCS"),
        ),
        Fee(
            "Sample Fee",
            datetime.date(1921, 7, 23),
            datetime.date(1949, 10, 1),
            Quantity(101, "USD", "$"),
            Quantity(123, "USD", "$"),
            Quantity(1, "USD", "$"),
        ),
    ],
)


class TestPDFGenerator:
    @pytest.mark.parametrize(
        "client,expected_len",
        [
            pytest.param(
                CLIENT_CASE_1,
                1,
                id="simple verification",
            ),
            pytest.param(
                CLIENT_CASE_2,
                2,
                id="float and int fees",
            ),
            pytest.param(
                CLIENT_CASE_3,
                3,
                id="3 fees",
            ),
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
            pytest.param(
                CLIENT_CASE_1,
                id="simple verification",
            ),
            pytest.param(
                CLIENT_CASE_2,
                id="float and int fees",
            ),
            pytest.param(
                CLIENT_CASE_3,
                id="3 fees",
            ),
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
