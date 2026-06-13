import os
import platform
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent


def get_font_asset(font_name):
    return BASE_DIR / "assets" / "fonts" / font_name


def get_system_font(font_name):
    if platform.system() == "Windows":
        return Path(os.path.join(os.path.expandvars("%windir%"), "Fonts", font_name))
    else:
        raise NotImplementedError("Only Windows is supported")
