from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.services.utils import *


def test_get_font_assets():
    font = get_font_asset("simfang.ttf")
    assert font is not None
    assert font.name == "simfang.ttf"


if __name__ == "__main__":
    test_get_font_assets()
