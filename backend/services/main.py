from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

import services.pdf_generator as pdf_generator
import services.utils as utils
